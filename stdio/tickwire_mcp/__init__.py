"""Tickwire MCP server: MT4/MT5 trading tools for AI agents, with the safety
built in (agent keys scoped to accounts, kill switches, the owner's pre-trade
hook, idempotent orders and truthful outcomes).

It is a thin client of the Tickwire agent API (``/v1/agent/…``, served by the
control plane); it never talks to terminals directly. Run it locally over
stdio (``tickwire-mcp stdio``) or hosted over streamable HTTP
(``tickwire-mcp http``). See ``docs/ai-agents.md``.
"""
from __future__ import annotations

__version__ = "0.1.2"          # before the imports below: api.py puts it in the User-Agent

from .server import build_server  # noqa: E402

__all__ = ["build_server", "__version__"]
