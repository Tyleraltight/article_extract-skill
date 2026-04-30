"""
article-extract — Hybrid web scraping & book extraction toolkit

Usage:
    from article_extract import web_search, web_extract, web_crawl

    results = web_search("query")
    content = web_extract("https://example.com")
    pages   = web_crawl("https://example.com", max_pages=10)
"""
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from web_search import web_search      # noqa: E402
from web_extract import web_extract    # noqa: E402
from web_crawl import web_crawl        # noqa: E402

__all__ = ["web_search", "web_extract", "web_crawl"]
