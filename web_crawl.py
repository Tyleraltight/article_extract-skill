"""
web_crawl(url, max_pages=20) -> list[dict]
Uses crawl4ai for multi-page crawling. Returns [{url, title, markdown}, ...].
"""
from __future__ import annotations
import asyncio
import logging
from typing import Any

from config import CRAWL_MAX_PAGES

log = logging.getLogger("web_crawl")


def web_crawl(start_url: str, max_pages: int | None = None) -> list[dict[str, Any]]:
    """Crawl multiple pages starting from start_url. Returns list of {url, title, markdown}."""
    limit = max_pages or CRAWL_MAX_PAGES
    return asyncio.run(_crawl(start_url, limit))


async def _crawl(start_url: str, max_pages: int) -> list[dict[str, Any]]:
    try:
        from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig

        browser_cfg = BrowserConfig(headless=True)
        run_cfg = CrawlerRunConfig(max_pages=max_pages)

        async with AsyncWebCrawler(config=browser_cfg) as crawler:
            result = await crawler.arun(url=start_url, config=run_cfg)

            if not result:
                return []

            # Single page result
            if hasattr(result, "markdown"):
                return [{
                    "url": result.url or start_url,
                    "title": result.metadata.get("title", "") if result.metadata else "",
                    "markdown": (result.markdown or "")[:8000],
                }]

            # Multi-page (CrawlResultContainer)
            pages = []
            for page in result:
                pages.append({
                    "url": page.url or "",
                    "title": page.metadata.get("title", "") if page.metadata else "",
                    "markdown": (page.markdown or "")[:8000],
                })
            return pages

    except Exception as e:
        log.error("web_crawl failed for %s: %s", start_url, e)
        return []


# ── CLI ───────────────────────────────────────────────────
if __name__ == "__main__":
    import json, sys, io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    url = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    pages = web_crawl(url)
    print(json.dumps([{"url": p["url"], "title": p["title"], "chars": len(p["markdown"])} for p in pages], indent=2))
