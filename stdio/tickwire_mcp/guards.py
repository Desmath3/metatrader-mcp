"""Front-door guards for the hosted MCP endpoint (``/mcp``).

:class:`BodyLimit` (BUG-069)
    A request body over ``TICKWIRE_MCP_MAX_BODY_BYTES`` (default 256 KB) gets
    413 ``payload_too_large`` before it reaches the protocol layer: at once
    when ``Content-Length`` says so, otherwise as soon as the streamed body
    passes the limit. Nothing is called and nothing is sent.

:class:`KeyCheck` (BUG-068)
    Before a JSON-RPC ``tools/call`` (alone or in a batch) the agent key is
    checked with the Tickwire API's ``GET /v1/agent/key-check`` (one indexed
    lookup, no terminal call), with a short timeout
    (``TICKWIRE_MCP_KEY_CHECK_TIMEOUT_S``, default 1 s). An invalid, expired
    or revoked key gets HTTP 401 ``invalid_agent_key`` at once, before any
    tool runs. Answers are cached by the key's fingerprint (valid keys for
    ``TICKWIRE_MCP_KEY_CHECK_TTL_S``, default 60 s; invalid keys for 30 s), so
    a busy agent costs one check a minute. When the check itself cannot be
    answered in time (API slow or down), the call goes ahead: the API still
    authenticates every tool call, so this never lets a bad key do anything.

    ``initialize``, ``tools/list`` and the other discovery methods need only a
    well-formed agent key (``twag_…``) and are not checked. That is on
    purpose: MCP directories (Glama, Smithery) list a server's tools with a
    placeholder key, and the tool list is public in the docs anyway. Delegated
    tokens from Sign in with Tickwire (``twad_…``) were just minted by the
    token exchange, so they are not checked again either.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from collections import OrderedDict

import anyio
import httpx

DEFAULT_MAX_BODY = 256 * 1024
AGENT_KEY_PREFIX = "twag_"
KEY_CHECK_PATH = "/v1/agent/key-check"


def _env_float(name: str, default: float) -> float:
    try:
        return float(os.environ.get(name, "") or default)
    except ValueError:
        return default


async def _send_json(send, status: int, body: dict, extra: list | None = None) -> None:
    await send({"type": "http.response.start", "status": status,
                "headers": [(b"content-type", b"application/json"),
                            (b"cache-control", b"no-store")] + (extra or [])})
    await send({"type": "http.response.body", "body": json.dumps(body).encode()})


async def read_body(receive, limit: int) -> tuple[bytes | None, list[dict]]:
    """Read the whole request body, or ``None`` once it passes ``limit``.
    Also returns the messages read (to replay them)."""
    chunks, size, msgs = [], 0, []
    while True:
        msg = await receive()
        msgs.append(msg)
        if msg["type"] != "http.request":
            return b"".join(chunks), msgs
        part = msg.get("body", b"")
        size += len(part)
        if size > limit:
            return None, msgs
        chunks.append(part)
        if not msg.get("more_body", False):
            return b"".join(chunks), msgs


def replay(body: bytes, receive):
    """A ``receive`` that hands the app ``body`` once, then the real stream."""
    done = False

    async def again():
        nonlocal done
        if not done:
            done = True
            return {"type": "http.request", "body": body, "more_body": False}
        return await receive()
    return again


def _headers(scope) -> dict[str, str]:
    return {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope.get("headers", [])}


class BodyLimit:
    """413 ``payload_too_large`` for an ``/mcp`` body over the limit (BUG-069)."""

    def __init__(self, app, *, mcp_path: str = "/mcp", max_bytes: int | None = None) -> None:
        self.app, self.mcp_path = app, mcp_path
        self.max_bytes = max_bytes if max_bytes is not None else int(
            _env_float("TICKWIRE_MCP_MAX_BODY_BYTES", DEFAULT_MAX_BODY))

    async def _too_large(self, send) -> None:
        await _send_json(send, 413, {"error": "payload_too_large",
                                     "message": f"the request body is over {self.max_bytes // 1024} KB; "
                                                "nothing was run"})

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or not scope["path"].startswith(self.mcp_path) \
                or scope.get("method") in ("GET", "HEAD", "OPTIONS", "DELETE"):
            return await self.app(scope, receive, send)
        length = _headers(scope).get("content-length", "").strip()
        if length.isdigit() and int(length) > self.max_bytes:
            return await self._too_large(send)
        body, _ = await read_body(receive, self.max_bytes)
        if body is None:
            return await self._too_large(send)
        return await self.app(scope, replay(body, receive), send)


def _calls_a_tool(body: bytes) -> bool:
    try:
        msg = json.loads(body)
    except (ValueError, UnicodeDecodeError):
        return False
    msgs = msg if isinstance(msg, list) else [msg]
    return any(isinstance(m, dict) and m.get("method") == "tools/call" for m in msgs)


def _fingerprint(key: str) -> str:
    return hashlib.sha256(key.encode()).hexdigest()


class KeyCheck:
    """401 ``invalid_agent_key`` for a ``tools/call`` with a dead agent key (BUG-068).

    ``key_of(headers)`` returns the request's agent key (or ``None``);
    ``challenge(message)`` the ``WWW-Authenticate`` value for the 401."""

    def __init__(self, app, *, base_url: str, key_of, mcp_path: str = "/mcp", transport=None,
                 challenge=None, timeout_s: float | None = None, ttl_s: float | None = None,
                 bad_ttl_s: float = 30.0, max_entries: int = 10_000, clock=time.monotonic) -> None:
        self.app, self.base_url, self.key_of = app, base_url.rstrip("/"), key_of
        self.mcp_path, self.transport = mcp_path, transport
        self.challenge = challenge or (lambda msg: b'Bearer realm="tickwire", error="invalid_token"')
        self.timeout_s = timeout_s if timeout_s is not None else _env_float(
            "TICKWIRE_MCP_KEY_CHECK_TIMEOUT_S", 1.0)
        self.ttl_s = ttl_s if ttl_s is not None else _env_float("TICKWIRE_MCP_KEY_CHECK_TTL_S", 60.0)
        self.bad_ttl_s, self.max_entries, self.clock = bad_ttl_s, max_entries, clock
        self._cache: OrderedDict[str, tuple[bool, float]] = OrderedDict()

    def _remember(self, fp: str, valid: bool) -> None:
        self._cache[fp] = (valid, self.clock() + (self.ttl_s if valid else self.bad_ttl_s))
        self._cache.move_to_end(fp)
        while len(self._cache) > self.max_entries:
            self._cache.popitem(last=False)

    async def valid(self, key: str) -> bool | None:
        """True / False when known, ``None`` when the check could not be answered."""
        fp = _fingerprint(key)
        hit = self._cache.get(fp)
        if hit is not None and hit[1] > self.clock():
            return hit[0]
        try:
            with anyio.fail_after(self.timeout_s):         # a hard deadline for the whole check
                async with httpx.AsyncClient(transport=self.transport, timeout=self.timeout_s) as c:
                    r = await c.get(self.base_url + KEY_CHECK_PATH,
                                    headers={"X-Tickwire-Agent-Key": key,
                                             "User-Agent": "tickwire-mcp key-check"})
        except (httpx.HTTPError, TimeoutError):
            return None
        if r.status_code == 401:
            self._remember(fp, False)
            return False
        if r.status_code == 200:
            self._remember(fp, True)
            return True
        return None          # an API without the route (404) or a 5xx: let the call decide

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or not scope["path"].startswith(self.mcp_path) \
                or scope.get("method") != "POST":
            return await self.app(scope, receive, send)
        key = self.key_of(_headers(scope))
        if not key or not key.startswith(AGENT_KEY_PREFIX):
            return await self.app(scope, receive, send)
        body, _ = await read_body(receive, 1 << 30)       # BodyLimit (outside) bounds it
        receive = replay(body or b"", receive)
        if body and _calls_a_tool(body) and await self.valid(key) is False:
            msg = "the agent key is invalid, expired or revoked"
            return await _send_json(send, 401, {"error": "invalid_agent_key", "message": msg},
                                    [(b"www-authenticate", self.challenge(msg))])
        return await self.app(scope, receive, send)
