"""HTTP client for the Tickwire agent API (``/v1/agent/…``).

The agent key goes in ``X-Tickwire-Agent-Key`` (agent keys are refused on the
terminal routes, so an agent can only ever use the guarded surface). The reason
goes in ``X-Reason`` (percent-encoded), the idempotency key in
``Idempotency-Key``, and ``X-Actor`` names the MCP client (the server records
it; the authoritative actor is the key). ``X-Tickwire-Tool`` names the tool
for the audit log. The key is never logged or echoed.
"""
from __future__ import annotations

from typing import Any
from urllib.parse import quote

import httpx

from . import __version__
from .idempotency import key_fingerprint

USER_AGENT = f"tickwire-mcp/{__version__}"


class TickwireApi:
    def __init__(self, base_url: str, agent_key: str, *, transport=None,
                 timeout: float = 45.0, client_label: str = "tickwire-mcp") -> None:
        self.base_url = base_url.rstrip("/")
        self._key = agent_key
        self.agent_fp = key_fingerprint(agent_key)
        self._transport = transport
        self._timeout = timeout
        self.client_label = client_label

    def __repr__(self) -> str:          # never show the key
        return f"TickwireApi({self.base_url!r})"

    def _headers(self, tool: str, extra: dict | None = None) -> dict:
        h = {"X-Tickwire-Agent-Key": self._key, "X-Tickwire-Tool": tool,
             "User-Agent": USER_AGENT, "X-Actor": self.client_label}
        if extra:
            h.update(extra)
        return h

    async def call(self, method: str, path: str, *, tool: str, params: dict | None = None,
                   json: Any = None, headers: dict | None = None) -> tuple[int, Any]:
        try:
            async with httpx.AsyncClient(transport=self._transport, timeout=self._timeout) as c:
                r = await c.request(method, self.base_url + path, params=params, json=json,
                                    headers=self._headers(tool, headers))
        except (httpx.ConnectError, httpx.ConnectTimeout, httpx.UnsupportedProtocol,
                httpx.InvalidURL) as exc:
            return 0, {"error": "tickwire_unreachable", "sent": False,
                       "message": f"could not reach the Tickwire API ({type(exc).__name__}); "
                                  "nothing was sent"}
        except httpx.HTTPError as exc:
            return 0, {"error": "tickwire_no_reply", "sent": "unknown", "outcome": "unknown",
                       "message": f"no reply from the Tickwire API ({type(exc).__name__}). If this "
                                  "was a trade it MAY have executed: call get_trade_status with "
                                  "the same idempotency_key before doing anything else."}
        try:
            body = r.json()
        except ValueError:
            body = {"error": "bad_response", "message": f"HTTP {r.status_code} without JSON"}
        return r.status_code, body

    async def get(self, path: str, *, tool: str, params: dict | None = None) -> tuple[int, Any]:
        return await self.call("GET", path, tool=tool, params=params)

    async def trade(self, account_id: str, order: dict, *, idempotency_key: str, reason: str,
                    tool: str) -> tuple[int, Any]:
        return await self.call(
            "POST", f"/v1/agent/accounts/{quote(account_id, safe='')}/trade", tool=tool,
            json=order, headers={"Idempotency-Key": idempotency_key,
                                 "X-Reason": quote(reason, safe=" ,.:;!?()-_/'\"@#$&*+=<>[]{}|~^`")})
