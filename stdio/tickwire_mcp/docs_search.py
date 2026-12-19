"""Read-only search over Tickwire's public docs, for the ``search_tickwire_docs`` tool.

The docs site publishes every page and the whole API reference as one Markdown
file, ``<docs>/llms-full.txt`` (pages separated by ``---`` lines, each starting
with ``# Title`` and a ``Source: <url>`` line). This module fetches it (cached),
splits it into sections by heading and ranks them with a plain term score.
No credentials are sent: it's a public, unauthenticated GET.

``TICKWIRE_DOCS_URL`` sets the docs origin (default ``https://tickwire.io``).
"""
from __future__ import annotations

import os
import re
import time
from dataclasses import dataclass

import httpx

from . import __version__

DEFAULT_DOCS_URL = "https://tickwire.io"
TTL_S = 3600.0
MAX_BYTES = 5_000_000
_WORD = re.compile(r"[a-z0-9_]+")
_PAGE_SPLIT = re.compile(r"\n---\n\n")
_HEADING = re.compile(r"^(#{1,3}) (.+)$", re.M)
_SOURCE = re.compile(r"^Source: (\S+)$", re.M)


def docs_url() -> str:
    return os.environ.get("TICKWIRE_DOCS_URL", DEFAULT_DOCS_URL).strip().rstrip("/")


@dataclass
class Section:
    page: str
    heading: str
    url: str
    text: str


def split_sections(full: str) -> list[Section]:
    """``llms-full.txt`` -> sections (a page's intro, then one per ## or ### heading)."""
    out: list[Section] = []
    for page in _PAGE_SPLIT.split(full):
        page = page.strip()
        if not page.startswith("# "):
            continue
        title = page.splitlines()[0][2:].strip()
        src = _SOURCE.search(page)
        url = src.group(1) if src else ""
        marks = [m for m in _HEADING.finditer(page) if len(m.group(1)) > 1]
        bounds = [0] + [m.start() for m in marks] + [len(page)]
        for i in range(len(bounds) - 1):
            chunk = page[bounds[i]:bounds[i + 1]].strip()
            if not chunk:
                continue
            heading = title if i == 0 else marks[i - 1].group(2).strip()
            anchor = "" if i == 0 else "#" + re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")
            out.append(Section(title, heading, url + anchor if url and i else url, chunk))
    return out


def _terms(s: str) -> list[str]:
    return _WORD.findall(s.lower())


def search(sections: list[Section], query: str, limit: int = 5) -> list[dict]:
    terms = [t for t in dict.fromkeys(_terms(query)) if len(t) > 1]
    if not terms:
        return []
    scored = []
    for s in sections:
        body = _terms(s.text)
        head = set(_terms(s.heading)) | set(_terms(s.page))
        counts = {t: body.count(t) for t in terms}
        matched = sum(1 for t in terms if counts[t] or t in head)
        if not matched:
            continue
        score = matched * 10 + sum(min(c, 5) for c in counts.values()) + 6 * sum(1 for t in terms if t in head)
        scored.append((score, -len(s.text), s))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [{"page": s.page, "section": s.heading, "url": s.url, "excerpt": s.text[:1500]}
            for _, _, s in scored[:limit]]


class DocsIndex:
    """Fetches and caches ``llms-full.txt``; thread-unsafe but async-safe enough for one server."""

    def __init__(self, base_url: str | None = None, *, transport=None, ttl_s: float = TTL_S,
                 clock=time.monotonic) -> None:
        self.base_url = (base_url or docs_url()).rstrip("/")
        self._transport = transport
        self._ttl = ttl_s
        self._clock = clock
        self._sections: list[Section] | None = None
        self._at = 0.0

    async def sections(self) -> list[Section]:
        if self._sections is not None and self._clock() - self._at < self._ttl:
            return self._sections
        async with httpx.AsyncClient(transport=self._transport, timeout=20.0,
                                     headers={"User-Agent": f"tickwire-mcp/{__version__}"},
                                     follow_redirects=True) as c:
            r = await c.get(f"{self.base_url}/llms-full.txt")
        r.raise_for_status()
        text = r.text[:MAX_BYTES]
        self._sections, self._at = split_sections(text), self._clock()
        return self._sections

    async def search(self, query: str, limit: int = 5) -> dict:
        try:
            sections = await self.sections()
        except (httpx.HTTPError, ValueError) as e:
            return {"error": "docs_unavailable",
                    "message": f"Couldn't fetch {self.base_url}/llms-full.txt ({type(e).__name__})."}
        results = search(sections, query, limit)
        return {"query": query, "results": results, "source": f"{self.base_url}/llms-full.txt"}
