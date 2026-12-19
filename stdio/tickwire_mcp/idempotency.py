"""Idempotency keys chosen for the agent.

Every mutating tool call carries an ``Idempotency-Key``:

* If the agent passes ``client_request_id``, the key is ``c-<client_request_id>``.
  Same id = same order, forever (the server keeps it). This is the precise way:
  an agent that wants two identical orders gives them two ids.
* Otherwise the key is **derived**: ``d-`` + SHA-256 of (a fingerprint of the
  agent key, the tool name, the normalized order, the time bucket). The reason
  text is left out on purpose: an LLM that repeats a call usually rephrases
  its reason. Within one server process, a repeat of the same call within the
  window reuses the first key even across a bucket boundary (sliding memory);
  across processes the time bucket is the fallback.

Trade-off (documented for users in ``docs/ai-agents.md``): with a derived key,
two *intentionally* identical orders inside the window (default 60 s) become
one order; the second call returns the first result with ``replayed: true``.
Pass distinct ``client_request_id`` values to place identical orders on
purpose. Conversely, a repeat that straddles a bucket boundary on a *different*
server process gets a new key; the server-side replay protection then cannot
help, which is why agents should prefer ``client_request_id`` and why the tools
tell them never to retry an ``unknown`` result with a new key.
"""
from __future__ import annotations

import hashlib
import json
import re
import threading
import time
from collections import OrderedDict


_SAFE_ID = re.compile(r"[A-Za-z0-9._:-]{1,100}")


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), default=str)


def key_fingerprint(agent_key: str) -> str:
    """Identifies the agent in derived keys without ever embedding the key."""
    return hashlib.sha256(("tickwire-mcp:" + agent_key).encode()).hexdigest()[:16]


class IdempotencyKeys:
    def __init__(self, window_s: float = 60.0, *, clock=time.time, max_entries: int = 10_000) -> None:
        self.window_s = float(window_s)
        self._clock = clock
        self._seen: OrderedDict[str, tuple[str, float]] = OrderedDict()
        self._max = max_entries
        self._lock = threading.Lock()

    def key_for(self, agent_fp: str, tool: str, args: dict,
                client_request_id: str | None) -> tuple[str, str]:
        """``agent_fp`` is :func:`key_fingerprint` of the agent key. Return
        (idempotency key, source) where source is
        ``client_request_id`` or ``derived``."""
        if client_request_id and client_request_id.strip():
            cid = client_request_id.strip()
            if not _SAFE_ID.fullmatch(cid):
                # Headers and URLs need a plain token; the mapping stays stable.
                cid = "h" + hashlib.sha256(cid.encode()).hexdigest()[:40]
            return "c-" + cid, "client_request_id"
        fp = hashlib.sha256(_canon({"a": agent_fp, "t": tool,
                                    "o": args}).encode()).hexdigest()
        now = self._clock()
        with self._lock:
            hit = self._seen.get(fp)
            if hit is not None and now - hit[1] < self.window_s:
                return hit[0], "derived"
            bucket = int(now // self.window_s) if self.window_s > 0 else int(now)
            key = "d-" + hashlib.sha256(f"{fp}:{bucket}".encode()).hexdigest()[:40]
            self._seen[fp] = (key, now)
            self._seen.move_to_end(fp)
            while len(self._seen) > self._max:
                self._seen.popitem(last=False)
            return key, "derived"
