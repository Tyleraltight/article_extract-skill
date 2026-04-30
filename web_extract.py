"""
web_extract(url) -> str
Fallback chain: Tavily -> Exa -> crawl4ai
Returns markdown text of the page content.
"""
from __future__ import annotations
import logging
from typing import Any

from config import EXA_API_KEY, TAVILY_API_KEY, EXTRACT_MAX_CHARS

log = logging.getLogger("web_extract")


# ── Tavily ────────────────────────────────────────────────
def _tavily(url: str) -> str | None:
    try:
        from tavily import TavilyClient
        client = TavilyClient(api_key=TAVILY_API_KEY)
        resp = client.extract(url, extract_depth="basic")
        if resp and resp.get("results"):
            content = resp["results"][0].get("raw_content") or resp["results"][0].get("content", "")
            return content[:EXTRACT_MAX_CHARS] if content else None
        return None
    except Exception as e:
        log.warning("Tavily extract failed for %s: %s", url, e)
        return None


# ── Exa ───────────────────────────────────────────────────
def _exa(url: str) -> str | None:
    try:
        from exa_py import Exa
        client = Exa(api_key=EXA_API_KEY)
        resp = client.get_contents([url], text={"max_characters": EXTRACT_MAX_CHARS})
        if resp and resp.results:
            return resp.results[0].text or None
        return None
    except Exception as e:
        log.warning("Exa extract failed for %s: %s", url, e)
        return None


# ── crawl4ai ──────────────────────────────────────────────
def _crawl4ai(url: str) -> str | None:
    try:
        import asyncio
        from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig

        async def _run():
            browser_cfg = BrowserConfig(headless=True)
            run_cfg = CrawlerRunConfig()
            async with AsyncWebCrawler(config=browser_cfg) as crawler:
                result = await crawler.arun(url=url, config=run_cfg)
                if result and result.markdown:
                    return result.markdown[:EXTRACT_MAX_CHARS]
                return None

        return asyncio.run(_run())
    except Exception as e:
        log.warning("crawl4ai extract failed for %s: %s", url, e)
        return None


# ── Public API ────────────────────────────────────────────
def web_extract(url: str) -> str:
    """Extract page content as markdown. Chain: Tavily -> Exa -> crawl4ai."""
    content = _tavily(url)
    if content:
        log.info("web_extract: Tavily succeeded for %s (%d chars)", url, len(content))
        return content

    log.info("web_extract: Tavily failed, trying Exa for %s", url)
    content = _exa(url)
    if content:
        log.info("web_extract: Exa succeeded for %s (%d chars)", url, len(content))
        return content

    log.info("web_extract: Exa failed, trying crawl4ai for %s", url)
    content = _crawl4ai(url)
    if content:
        log.info("web_extract: crawl4ai succeeded for %s (%d chars)", url, len(content))
        return content

    log.error("web_extract: all providers failed for %s", url)
    return f"[Failed to extract content from {url}]"


# ── CLI ───────────────────────────────────────────────────
if __name__ == "__main__":
    import sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    print(web_extract(url))
