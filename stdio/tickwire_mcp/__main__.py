"""Run the Tickwire MCP server.

Local (stdio), for Claude Desktop / Claude Code / Cursor on your machine::

    TICKWIRE_AGENT_KEY=twag_… TICKWIRE_API_URL=https://api.tickwire.io tickwire-mcp stdio

Hosted (streamable HTTP), one server for many agents; each MCP client sends its
own agent key as ``Authorization: Bearer twag_…``::

    TICKWIRE_API_URL=https://api.tickwire.io \\
    TICKWIRE_MCP_ALLOWED_HOSTS=api.tickwire.io tickwire-mcp http --port 8765

Environment:

``TICKWIRE_API_URL``                 Tickwire API base (default ``https://api.tickwire.io``)
``TICKWIRE_SANDBOX``                 ``1`` (or ``--sandbox``): use the sandbox instead
``TICKWIRE_SANDBOX_URL``             the sandbox API base; required with ``--sandbox`` (no
                                     sandbox host is built in, and it never falls back to live)
``TICKWIRE_DOCS_URL``                docs site for ``search_tickwire_docs`` (default
                                     ``https://tickwire.io``; public, no key sent)
``TICKWIRE_AGENT_KEY``               stdio only: the agent key
``TICKWIRE_MCP_IDEMPOTENCY_WINDOW_S`` window for derived idempotency keys (default 60)
``TICKWIRE_MCP_ALLOWED_HOSTS``       http only: comma-separated Host values accepted
                                     (DNS-rebinding protection); unset = localhost only.
                                     The host of ``TICKWIRE_MCP_PUBLIC_URL`` is always added
``TICKWIRE_MCP_ALLOWED_ORIGINS``     http only: extra comma-separated Origin values accepted.
                                     Requests without Origin are always fine; the public URL's
                                     origin and the AI apps' web origins (claude.ai, claude.com,
                                     chatgpt.com) are always accepted
``TICKWIRE_MCP_PUBLIC_URL``          http only: this server's public URL, exactly as users type
                                     it into Claude or ChatGPT (``https://api.<domain>/mcp``, or
                                     ``https://tickwire-gw.fly.dev/mcp`` while there is no
                                     domain). With ``TICKWIRE_OAUTH_ISSUER`` and
``TICKWIRE_MCP_RS_SECRET``           it turns on Sign in with Tickwire for AI apps
                                     (see ``tickwire_mcp/oauth.py``)
``TICKWIRE_MCP_MAX_BODY_BYTES``      http only: largest request body on ``/mcp`` (default 262144,
                                     256 KB); bigger bodies get 413 ``payload_too_large``
``TICKWIRE_MCP_KEY_CHECK_TIMEOUT_S`` http only: how long the key check before ``tools/call``
                                     may take (default 1); see ``tickwire_mcp/guards.py``
``TICKWIRE_MCP_KEY_CHECK_TTL_S``     http only: how long a valid key's check is cached (default 60)

Hosted auth: ``initialize`` and ``tools/list`` need only a well-formed agent key
(``twag_…``), on purpose, so MCP directories can list the tools with a
placeholder key. ``tools/call`` checks the key first: an invalid, expired or
revoked key gets 401 ``invalid_agent_key`` at once (``guards.py``).

Hosted mode also serves ``GET /healthz`` (no auth, no secrets): 200
``{"status": "ok"}`` when ``TICKWIRE_API_URL`` is set, 503 otherwise.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from urllib.parse import urlsplit

from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

from . import __version__
from .api import TickwireApi
from .idempotency import key_fingerprint
from .guards import BodyLimit, KeyCheck
from .oauth import IDENTITY_HEADER, AuthConfig, McpAuthGuard, _challenge
from .server import build_server

DEFAULT_API_URL = "https://api.tickwire.io"
MCP_PATH = "/mcp"
TRUE = ("1", "true", "yes", "on")


class MissingKey(Exception):
    pass


class ConfigError(Exception):
    pass


def sandbox_enabled() -> bool:
    return os.environ.get("TICKWIRE_SANDBOX", "").strip().lower() in TRUE


def api_url(sandbox: bool | None = None) -> str:
    """The Tickwire API base. In sandbox mode (``sandbox=True`` or TICKWIRE_SANDBOX set),
    TICKWIRE_SANDBOX_URL, which is then required."""
    if sandbox or (sandbox is None and sandbox_enabled()):
        url = os.environ.get("TICKWIRE_SANDBOX_URL", "").strip()
        if not url:
            raise ConfigError("TICKWIRE_SANDBOX is set but TICKWIRE_SANDBOX_URL is not: "
                              "set the sandbox API URL (the server never falls back to live)")
        return url.rstrip("/")
    return os.environ.get("TICKWIRE_API_URL", DEFAULT_API_URL).rstrip("/")


def stdio_factory(transport=None, base_url: str | None = None):
    key = os.environ.get("TICKWIRE_AGENT_KEY", "").strip()

    def factory(ctx: Context) -> TickwireApi:
        if not key:
            raise MissingKey("set TICKWIRE_AGENT_KEY to an agent key (twag_…)")
        return TickwireApi(base_url or api_url(), key, transport=transport)
    return factory


def bearer_key(headers) -> str | None:
    if not headers:
        return None
    auth = headers.get("authorization") or ""
    if auth.lower().startswith("bearer "):
        tok = auth[7:].strip()
        return tok or None
    if auth.strip().startswith("twag_"):
        return auth.strip()
    tok = headers.get("x-tickwire-agent-key")
    return tok.strip() if tok else None


def http_factory(transport=None, base_url: str | None = None):
    def factory(ctx: Context) -> TickwireApi:
        key = bearer_key(ctx.headers)
        if not key:
            raise MissingKey("send the agent key as Authorization: Bearer twag_…")
        api = TickwireApi(base_url or api_url(), key, transport=transport)
        ident = (ctx.headers or {}).get(IDENTITY_HEADER)
        if ident:       # a connected app: its delegated token changes per request
            api.agent_fp = key_fingerprint("agent-key-id:" + ident)
        return api
    return factory


class RequireAgentKey:
    """ASGI guard for hosted mode: MCP requests without an agent key get a 401
    before reaching the protocol layer. The key itself is checked by the
    Tickwire API on every tool call."""

    def __init__(self, app) -> None:
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and scope["path"].startswith(MCP_PATH):
            headers = {k.decode("latin-1").lower(): v.decode("latin-1")
                       for k, v in scope.get("headers", [])}
            key = bearer_key(headers)
            if not key or not key.startswith("twag_"):
                body = json.dumps({"error": "missing_agent_key",
                                   "message": "send a Tickwire agent key as "
                                              "Authorization: Bearer twag_…"}).encode()
                await send({"type": "http.response.start", "status": 401,
                            "headers": [(b"content-type", b"application/json"),
                                        (b"www-authenticate", b'Bearer realm="tickwire"')]})
                await send({"type": "http.response.body", "body": body})
                return
        await self.app(scope, receive, send)


HEALTH_PATH = "/healthz"


class Health:
    """``GET /healthz`` (no auth, no secrets): 200 ``{"status": "ok"}`` when the
    server is serving and knows where the Tickwire API is; 503
    ``{"status": "not_configured"}`` when ``TICKWIRE_API_URL`` is unset (it would
    fall back to the placeholder default and every tool call would fail). It
    doesn't call the API: that needs an agent key, which only clients have."""

    def __init__(self, app, base_url: str | None = None) -> None:
        self.app, self.base_url = app, base_url

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and scope["path"] == HEALTH_PATH:
            configured = bool(self.base_url or os.environ.get("TICKWIRE_API_URL", "").strip())
            status, body = ((200, {"status": "ok"}) if configured else
                            (503, {"status": "not_configured",
                                   "reason": "TICKWIRE_API_URL is not set"}))
            if scope.get("method") not in ("GET", "HEAD"):
                status, body = 405, {"error": "method_not_allowed", "message": "use GET"}
            payload = json.dumps(body).encode()
            await send({"type": "http.response.start", "status": status,
                        "headers": [(b"content-type", b"application/json"),
                                    (b"cache-control", b"no-store")]})
            await send({"type": "http.response.body",
                        "body": b"" if scope.get("method") == "HEAD" else payload})
            return
        await self.app(scope, receive, send)


# Web origins of the AI apps that connect to the hosted server. Their
# connectors call from their servers (no Origin header), but a browser-side
# request from these pages must not be refused as DNS rebinding.
AI_APP_ORIGINS = ("https://claude.ai", "https://claude.com", "https://chatgpt.com")


def _csv(name: str) -> list[str]:
    return [v.strip() for v in os.environ.get(name, "").split(",") if v.strip()]


def transport_security(allowed_hosts: list[str] | None,
                       public_url: str = "") -> TransportSecuritySettings | None:
    """DNS-rebinding settings for the hosted transport.

    Hosts: ``allowed_hosts`` (or ``TICKWIRE_MCP_ALLOWED_HOSTS``) plus the host of
    the public URL, so the one setting that names the public address is enough
    (``tickwire-gw.fly.dev`` while there is no domain: the gateway keeps the
    client's Host header). Nothing configured: ``None``, the SDK's localhost-only
    default. Origins: the public URL's origin, :data:`AI_APP_ORIGINS` and
    ``TICKWIRE_MCP_ALLOWED_ORIGINS``; a request without Origin always passes."""
    hosts = list(allowed_hosts) if allowed_hosts is not None else _csv("TICKWIRE_MCP_ALLOWED_HOSTS")
    origins = list(AI_APP_ORIGINS) + _csv("TICKWIRE_MCP_ALLOWED_ORIGINS")
    p = urlsplit(public_url) if public_url else None
    if p and p.scheme == "https" and p.hostname:
        netloc = p.netloc.lower()
        hosts += [netloc, f"{netloc}:*"] if p.port is None else [netloc]
        origins.append(f"https://{netloc}")
    if not hosts:
        return None
    return TransportSecuritySettings(allowed_hosts=list(dict.fromkeys(hosts)),
                                     allowed_origins=list(dict.fromkeys(origins)))


def http_app(*, transport=None, base_url: str | None = None, allowed_hosts: list[str] | None = None,
             oauth: AuthConfig | None = None):
    """The hosted ASGI app (stateless streamable HTTP, JSON responses), plus
    an unauthenticated ``GET /healthz`` (see :class:`Health`). With OAuth
    configured (``oauth`` or the environment, see :mod:`.oauth`) it also
    accepts Sign in with Tickwire access tokens."""
    server = build_server(_safe(http_factory(transport, base_url)))
    oauth = oauth if oauth is not None else AuthConfig.from_env(base_url or api_url())
    public = oauth.resource or os.environ.get("TICKWIRE_MCP_PUBLIC_URL", "").strip()
    security = transport_security(allowed_hosts, public)
    app = server.streamable_http_app(streamable_http_path=MCP_PATH, stateless_http=True,
                                     json_response=True, transport_security=security)
    # Outside in: health, body limit (BUG-069), credentials, key check before
    # tools/call (BUG-068), the protocol. See guards.py.
    checked = KeyCheck(app, base_url=base_url or api_url(), key_of=bearer_key, mcp_path=MCP_PATH,
                       transport=transport,
                       challenge=(lambda msg: _challenge(oauth, "invalid_token", msg))
                       if oauth.enabled else None)
    if oauth.enabled:
        guarded = McpAuthGuard(checked, config=oauth, mcp_path=MCP_PATH, transport=transport)
    else:
        guarded = RequireAgentKey(checked)
    return Health(BodyLimit(guarded, mcp_path=MCP_PATH), base_url)


def _safe(factory):
    """Turn a missing key into a readable tool error (never the key itself)."""
    def wrapped(ctx: Context) -> TickwireApi:
        try:
            return factory(ctx)
        except MissingKey as exc:
            from mcp.server.mcpserver.exceptions import ToolError
            raise ToolError(str(exc)) from None
    return wrapped


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="tickwire-mcp", description="Tickwire MCP server")
    p.add_argument("--version", action="version", version=f"tickwire-mcp {__version__}")
    p.add_argument("--sandbox", action="store_true",
                   help="use the sandbox (TICKWIRE_SANDBOX_URL) instead of TICKWIRE_API_URL")
    sub = p.add_subparsers(dest="mode")
    sub.add_parser("stdio", help="serve one agent over stdio (default)")
    h = sub.add_parser("http", help="serve many agents over streamable HTTP")
    h.add_argument("--host", default="127.0.0.1")
    h.add_argument("--port", type=int, default=8765)
    args = p.parse_args(argv)
    sandbox = args.sandbox or sandbox_enabled()
    try:
        target = api_url(sandbox)
    except ConfigError as exc:
        print(f"tickwire-mcp: {exc}", file=sys.stderr)
        raise SystemExit(2) from None
    print(f"tickwire-mcp {__version__}: {'sandbox' if sandbox else 'live'} API at {target}", file=sys.stderr)
    if args.mode == "http":
        import uvicorn
        uvicorn.run(http_app(base_url=target), host=args.host, port=args.port, log_level="info",
                    lifespan="on")
        return
    if not os.environ.get("TICKWIRE_AGENT_KEY"):
        print("tickwire-mcp: TICKWIRE_AGENT_KEY is not set", file=sys.stderr)
    build_server(_safe(stdio_factory(base_url=target))).run("stdio")


if __name__ == "__main__":
    main()
