"""
web_search(query, num_results=10) -> list[dict]
Fallback chain: DuckDuckGo (ddgs) -> Exa
"""
from __future__ import annotations
import logging
from typing import Any

from config import EXA_API_KEY, SEARCH_RESULTS

log = logging.getLogger("web_search")


# ── DDG ───────────────────────────────────────────────────
def _ddg(query: str, num: int) -> list[dict[str, Any]] | None:
    try:
        from ddgs import DDGS
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=num))
        return [
            {"title": r.get("title", ""), "url": r.get("href", ""), "snippet": r.get("body", "")}
            for r in results
        ]
    except Exception as e:
        log.warning("DDG failed: %s", e)
        return None


# ── Exa ───────────────────────────────────────────────────
def _exa(query: str, num: int) -> list[dict[str, Any]] | None:
    try:
        from exa_py import Exa
        client = Exa(api_key=EXA_API_KEY)
        resp = client.search(query, num_results=num, type="auto")
        return [
            {"title": r.title or "", "url": r.url, "snippet": r.text or ""}
            for r in resp.results
        ]
    except Exception as e:
        log.warning("Exa search failed: %s", e)
        return None


# ── Public API ────────────────────────────────────────────
def web_search(query: str, num_results: int | None = None) -> list[dict[str, Any]]:
    """Search the web. Returns list of {title, url, snippet}. Chain: DDG -> Exa."""
    num = num_results or SEARCH_RESULTS

    results = _ddg(query, num)
    if results:
        log.info("web_search: DDG returned %d results", len(results))
        return results

    log.info("web_search: DDG unavailable, falling back to Exa")
    results = _exa(query, num)
    if results:
        log.info("web_search: Exa returned %d results", len(results))
        return results

    log.error("web_search: all providers failed")
    return []


# ── CLI ───────────────────────────────────────────────────
if __name__ == "__main__":
    import json, sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    q = " ".join(sys.argv[1:]) or "Python web scraping 2026"
    print(json.dumps(web_search(q), indent=2, ensure_ascii=False))
