"""OAuth for the hosted MCP server (MCP authorization spec 2026-07-28).

The hosted server is an OAuth 2.1 resource server. This ASGI guard sits in
front of the MCP app and:

* serves RFC 9728 Protected Resource Metadata at
  ``/.well-known/oauth-protected-resource/mcp`` and
  ``/.well-known/oauth-protected-resource``;
* answers every unauthenticated or badly authenticated ``/mcp`` request with
  **HTTP 401** and ``WWW-Authenticate: Bearer resource_metadata="…",
  scope="tickwire.read tickwire.trade"`` (plus ``error="invalid_token"`` when a
  token was sent), which is what makes ChatGPT, Claude and the other apps
  start "Sign in with Tickwire" or refresh their token;
* accepts two credentials in ``Authorization: Bearer`` (an agent key is also
  accepted bare in ``Authorization`` or in ``X-Tickwire-Agent-Key``):

  - an agent key (``twag_…``), exactly as before (developer tools);
  - an OAuth access token (``twoa_…``) from the Tickwire authorization server.
    On **every** request it is exchanged at the authorization server
    (RFC 8693, authenticated with this server's resource URL and
    ``TICKWIRE_MCP_RS_SECRET``) for a short-lived delegated token. The
    exchange checks the token's audience (it must be *this* server's
    resource URL), expiry, revocation, the connection (grant) and its agent
    key. Only the delegated token goes on to the agent API: the user's access
    token is never passed through.

Anything else (including a client-supplied delegated token) gets 401. Tokens
are never logged or echoed.

Environment: ``TICKWIRE_MCP_PUBLIC_URL`` (this server's canonical URL, e.g.
``https://api.tickwire.io/mcp``), ``TICKWIRE_OAUTH_ISSUER``,
``TICKWIRE_MCP_RS_SECRET``. Without all three, OAuth is off and only agent
keys work. While there is no domain the public URL is the gateway's own
``https://tickwire-gw.fly.dev/mcp`` and the issuer ``https://tickwire-gw.fly.dev``
(the gateway serves ``/mcp`` and this metadata on that host). Optional:
``TICKWIRE_DOCS_URL`` (the website), for ``resource_documentation``.
"""
from __future__ import annotations

import json
import logging
import os
from dataclasses import dataclass
from urllib.parse import quote, urlsplit

import httpx

log = logging.getLogger(__name__)

AGENT_KEY_PREFIX = "twag_"
ACCESS_PREFIX = "twoa_"
DELEGATED_PREFIX = "twad_"
SCOPES = "tickwire.read tickwire.trade"
TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange"
ACCESS_TOKEN_TYPE = "urn:ietf:params:oauth:token-type:access_token"
# Set by the guard only (client-supplied values are dropped): the agent key id
# behind a connected app, so derived idempotency keys stay stable.
IDENTITY_HEADER = "x-tickwire-mcp-identity"
# The website's page on connecting AI apps (site/src/lib/ai-apps.js).
DOCS_PAGE = "/ai-agents"
_STRIP = {b"authorization", b"x-tickwire-agent-key", IDENTITY_HEADER.encode()}


def canonical(url: str) -> str:
    p = urlsplit(url.strip())
    host = (p.hostname or "").lower()
    if p.port and not ((p.scheme == "https" and p.port == 443) or (p.scheme == "http" and p.port == 80)):
        host = f"{host}:{p.port}"
    return f"{p.scheme.lower()}://{host}{p.path.rstrip('/')}"


@dataclass(frozen=True)
class AuthConfig:
    resource: str = ""        # canonical URL of this MCP endpoint
    issuer: str = ""
    rs_secret: str = ""
    token_url: str = ""       # the authorization server's token endpoint (internal URL is fine)
    documentation: str = ""   # the public "connect an AI app" page; omitted when unknown

    @property
    def enabled(self) -> bool:
        return bool(self.resource and self.issuer and self.rs_secret and self.token_url)

    @property
    def metadata_url(self) -> str:
        p = urlsplit(self.resource)
        return f"{p.scheme}://{p.netloc}/.well-known/oauth-protected-resource{p.path}"

    def metadata_paths(self) -> tuple[str, ...]:
        path = urlsplit(self.resource).path
        return ("/.well-known/oauth-protected-resource" + path,
                "/.well-known/oauth-protected-resource")

    def metadata(self) -> dict:
        return {"resource": self.resource, "authorization_servers": [self.issuer],
                "scopes_supported": SCOPES.split(), "bearer_methods_supported": ["header"],
                "resource_name": "Tickwire MCP (MT4/MT5)",
                **({"resource_documentation": self.documentation} if self.documentation else {})}

    @classmethod
    def from_env(cls, api_url: str) -> "AuthConfig":
        res = os.environ.get("TICKWIRE_MCP_PUBLIC_URL", "").strip()
        issuer = os.environ.get("TICKWIRE_OAUTH_ISSUER", "").strip().rstrip("/")
        docs = os.environ.get("TICKWIRE_DOCS_URL", "").strip().rstrip("/")
        return cls(resource=canonical(res) if res else "", issuer=issuer,
                   rs_secret=os.environ.get("TICKWIRE_MCP_RS_SECRET", ""),
                   token_url=api_url.rstrip("/") + "/oauth/token",
                   documentation=docs + DOCS_PAGE if docs else "")


class ExchangeFailed(Exception):
    def __init__(self, status: int, error: str, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.error = error
        self.message = message


async def exchange(cfg: AuthConfig, access_token: str, *, transport=None) -> dict:
    """RFC 8693 exchange at the authorization server. Returns its JSON answer
    (``access_token`` is the delegated token, ``agent_key_id`` the identity)."""
    import base64
    cred = f"{quote(cfg.resource, safe='')}:{quote(cfg.rs_secret, safe='')}"
    headers = {"Authorization": "Basic " + base64.b64encode(cred.encode()).decode(),
               "Content-Type": "application/x-www-form-urlencoded"}
    data = {"grant_type": TOKEN_EXCHANGE, "subject_token": access_token,
            "subject_token_type": ACCESS_TOKEN_TYPE}
    try:
        async with httpx.AsyncClient(transport=transport, timeout=10.0) as c:
            r = await c.post(cfg.token_url, data=data, headers=headers)
    except httpx.HTTPError as exc:
        raise ExchangeFailed(503, "authorization_server_unreachable",
                             f"could not check the token ({type(exc).__name__}); try again") from None
    try:
        body = r.json()
    except ValueError:
        body = {}
    if r.status_code == 200 and isinstance(body.get("access_token"), str) \
            and body["access_token"].startswith(DELEGATED_PREFIX):
        return body
    if r.status_code == 400 and body.get("error") == "invalid_grant":
        raise ExchangeFailed(401, "invalid_token", str(body.get("error_description") or
                                                       "the access token is invalid"))
    if r.status_code == 429:
        raise ExchangeFailed(429, "rate_limited", "too many requests; slow down")
    log.error("token exchange failed with HTTP %s (%s)", r.status_code, body.get("error"))
    raise ExchangeFailed(503, "authorization_unavailable",
                         "the Tickwire sign-in service is not available right now")


def _challenge(cfg: AuthConfig, error: str | None, description: str | None) -> bytes:
    parts = [f'resource_metadata="{cfg.metadata_url}"', f'scope="{SCOPES}"']
    if error:
        parts.insert(0, f'error="{error}"')
        if description:
            safe = description.replace('"', "'").replace("\\", "/")
            parts.append(f'error_description="{safe}"')
    return ("Bearer " + ", ".join(parts)).encode("latin-1", "replace")


class McpAuthGuard:
    """ASGI guard for the hosted MCP server (see the module docstring)."""

    def __init__(self, app, *, config: AuthConfig, mcp_path: str = "/mcp", transport=None) -> None:
        self.app = app
        self.cfg = config
        self.mcp_path = mcp_path
        self.transport = transport

    async def _json(self, send, status: int, body: dict, extra: list | None = None) -> None:
        headers = [(b"content-type", b"application/json"), (b"cache-control", b"no-store")]
        await send({"type": "http.response.start", "status": status,
                    "headers": headers + (extra or [])})
        await send({"type": "http.response.body", "body": json.dumps(body).encode()})

    async def _deny(self, send, status: int, error: str, message: str, *, token_sent: bool) -> None:
        extra = []
        if status in (401, 403):
            extra.append((b"www-authenticate",
                          _challenge(self.cfg, error if token_sent else None,
                                     message if token_sent else None)))
        await self._json(send, status, {"error": error, "message": message}, extra)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        path = scope["path"]
        if path in self.cfg.metadata_paths():
            if scope["method"] not in ("GET", "HEAD"):
                return await self._json(send, 405, {"error": "method_not_allowed",
                                                     "message": "use GET"})
            return await self._json(send, 200, self.cfg.metadata(),
                                    [(b"access-control-allow-origin", b"*")])
        if not path.startswith(self.mcp_path):
            return await self.app(scope, receive, send)
        raw = scope.get("headers", [])
        headers = {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in raw}
        auth = headers.get("authorization", "")
        token = auth[7:].strip() if auth.lower().startswith("bearer ") else ""
        if not token and auth.strip().startswith(AGENT_KEY_PREFIX):
            # API-key style clients (directory health checks) send the agent
            # key bare, without "Bearer ". Agent keys only, never OAuth tokens.
            token = auth.strip()
        from_header = False
        if not token and not auth:
            token = headers.get("x-tickwire-agent-key", "").strip()
            from_header = True
        if not token:
            return await self._deny(send, 401, "missing_credentials",
                                    "sign in with Tickwire, or send an agent key as "
                                    "Authorization: Bearer twag_…", token_sent=False)
        if token.startswith(AGENT_KEY_PREFIX):
            kept = [(k, v) for k, v in raw if k.lower() not in _STRIP]
            kept.append((b"authorization", f"Bearer {token}".encode("latin-1")))
            return await self.app(dict(scope, headers=kept), receive, send)
        if from_header or not token.startswith(ACCESS_PREFIX):
            return await self._deny(send, 401, "invalid_token",
                                    "this is not a Tickwire access token or agent key",
                                    token_sent=True)
        try:
            out = await exchange(self.cfg, token, transport=self.transport)
        except ExchangeFailed as exc:
            return await self._deny(send, exc.status, exc.error, exc.message, token_sent=True)
        kept = [(k, v) for k, v in raw if k.lower() not in _STRIP]
        kept.append((b"x-tickwire-agent-key", out["access_token"].encode("latin-1")))
        ident = str(out.get("agent_key_id") or "")
        if ident:
            kept.append((IDENTITY_HEADER.encode(), ident.encode("latin-1", "replace")))
        return await self.app(dict(scope, headers=kept), receive, send)
