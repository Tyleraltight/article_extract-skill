---
name: article-extract
description: Hybrid web scraping and book extraction toolkit. Use for: web search with fallback chain (DDG → Exa), page content extraction (Tavily → Exa → crawl4ai), multi-page crawling (crawl4ai), Z-Library book search/download, and EPUB-to-text conversion. Triggers include "search the web", "extract page content", "crawl a site", "download book from zlibrary", "convert epub to text", or any web scraping/book extraction task.
allowed-tools: Bash(python*), Bash(pip*), Bash(npx agent-browser:*)
---

# article-extract — Web Scraping & Book Extraction Skill

Hybrid fallback scraping toolkit + Z-Library book downloader.

## Quick Start

```bash
pip install -r requirements.txt
```

## Web Hybrid Fallback Chain

| Tool | Priority Chain |
|------|----------------|
| `web_search(query)` | DDG (free) → Exa |
| `web_extract(url)` | Tavily (1000/mo) → Exa → crawl4ai |
| `web_crawl(url)` | crawl4ai |

```python
from article_extract import web_search, web_extract, web_crawl

# Search → [{title, url, snippet}]
results = web_search("Python asyncio tutorial", num_results=5)

# Extract → markdown string
content = web_extract("https://example.com/article")

# Crawl → [{url, title, markdown}]
pages = web_crawl("https://example.com", max_pages=10)
```

### CLI

```bash
python web_search.py "your query"
python web_extract.py https://example.com
python web_crawl.py https://example.com
```

## Z-Library Book Download

### Step 1: Search via API

```python
from zlibrary_api import ZlibraryAPI

api = ZlibraryAPI(email="your@email.com", password="yourpassword", domain="zh.zlib.li")
api.login()

results = api.search("Antifragile")
for book in results:
    print(f"{book['title']} ({book['extension']}, {book['size']})")
    print(f"  URL: {book['url']}")
```

CLI:

```bash
python zlibrary_api.py "book title" --email your@email.com --password pass
```

### Step 2: Download via agent-browser

Z-Library download endpoints have JS challenges — use `agent-browser` (NOT Playwright/Selenium) to bypass:

```bash
# Login once, save session
npx agent-browser --session-name zlib open "https://zh.zlib.li"
# ... login flow, then close ...

# Open download URL (JS challenge handled by browser)
npx agent-browser --session-name zlib open "https://zh.zlib.li/dl/HASH_ID"

# File auto-downloads to default path
```

### Step 3: Convert EPUB to Text

```python
from epub2txt import convert

text = convert("/path/to/book.epub", "./output.txt")
```

CLI:

```bash
python epub2txt.py /tmp/book.epub ./book_extract/output.txt
```

### Full Automated Workflow

```bash
# 1. Search
python zlibrary_api.py "你一生的故事" --email your@email.com --password pass

# 2. Download via agent-browser with saved session
npx agent-browser --session-name zlib open "https://zh.zlib.li/dl/HASH_ID"

# 3. Convert (EPUB auto-downloaded to /tmp or agent-browser download dir)
python epub2txt.py /tmp/downloaded_book.epub ./book_extract/book.txt
```

## Configuration

### Web Tools API Keys

Set via environment variables or edit `config.py`:

```bash
export EXA_API_KEY="your-exa-key"
export TAVILY_API_KEY="your-tavily-key"
```

### Z-Library Credentials

Set via environment variables or pass directly:

```bash
export ZLIB_EMAIL="your@email.com"
export ZLIB_PASSWORD="yourpassword"
```

### Agent Browser Proxy

For users behind a proxy (e.g., GFW):

```bash
# Configure once in agent-browser.json or pass via CLI
npx agent-browser --proxy http://127.0.0.1:6922 open <url>
```

## Dependencies

```
ddgs tavily-python exa_py crawl4ai requests beautifulsoup4 ebooklib
```

Or: `pip install -r requirements.txt`

Also requires `agent-browser` for Z-Library downloads:

```bash
npm i -g agent-browser
npx agent-browser install   # first time only
```
