"""
article-extract — Configuration
API keys loaded from environment variables with fallback defaults.
"""
import os

# ── API Keys ──────────────────────────────────────────────
EXA_API_KEY = os.getenv("EXA_API_KEY", "")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

# ── Z-Library ─────────────────────────────────────────────
ZLIB_EMAIL = os.getenv("ZLIB_EMAIL", "")
ZLIB_PASSWORD = os.getenv("ZLIB_PASSWORD", "")
ZLIB_DOMAIN = os.getenv("ZLIB_DOMAIN", "zh.zlib.li")

# ── Defaults ──────────────────────────────────────────────
SEARCH_RESULTS = 10        # default number of search results
EXTRACT_MAX_CHARS = 8000   # max chars per extraction
CRAWL_MAX_PAGES = 20       # max pages for crawl
