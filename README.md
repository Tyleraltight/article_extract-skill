# article-extract

[中文](#中文) | [English](#english)

---

## English

Hybrid web scraping and book extraction toolkit as a Claude Code Skill.

### Features

- **Web Search** — Fallback chain: DuckDuckGo (free) → Exa
- **Content Extract** — Fallback chain: Tavily (1000/mo) → Exa → crawl4ai
- **Multi-page Crawl** — crawl4ai powered
- **Z-Library Download** — eapi search + agent-browser for JS-protected download endpoints
- **EPUB to Text** — Convert `.epub` files to plain text

### Install

```bash
pip install -r requirements.txt
```

For Z-Library downloads, also install agent-browser:

```bash
npm i -g agent-browser
npx agent-browser install
```

### Usage

#### Web Search

```python
from article_extract import web_search

results = web_search("Python asyncio tutorial", num_results=5)
for r in results:
    print(f"{r['title']}\n  {r['url']}\n  {r['snippet'][:80]}")
```

```bash
python web_search.py "your query"
```

#### Content Extract

```python
from article_extract import web_extract

markdown = web_extract("https://example.com/article")
print(markdown)
```

```bash
python web_extract.py https://example.com
```

#### Multi-page Crawl

```python
from article_extract import web_crawl

pages = web_crawl("https://example.com", max_pages=10)
for p in pages:
    print(f"{p['title']}: {len(p['markdown'])} chars")
```

```bash
python web_crawl.py https://example.com
```

#### Z-Library Book Download

```bash
# Step 1: Search via API
python zlibrary_api.py "Antifragile" --email your@email.com --password pass

# Step 2: Download via agent-browser (handles JS challenges)
npx agent-browser --session-name zlib open "https://zh.zlib.li/dl/HASH_ID"

# Step 3: Convert EPUB to text
python epub2txt.py /tmp/book.epub ./output/book.txt
```

#### EPUB to Text

```bash
python epub2txt.py input.epub output.txt
```

### Configuration

Set environment variables:

```bash
export EXA_API_KEY="your-exa-key"
export TAVILY_API_KEY="your-tavily-key"
export ZLIB_EMAIL="your@email.com"
export ZLIB_PASSWORD="yourpassword"
```

### Fallback Chains

| Tool | Priority |
|------|----------|
| `web_search` | DDG (free) → Exa |
| `web_extract` | Tavily (1000/mo) → Exa → crawl4ai |
| `web_crawl` | crawl4ai |

### Dependencies

`ddgs` `tavily-python` `exa_py` `crawl4ai` `requests` `beautifulsoup4` `ebooklib`

### License

MIT

---

## 中文

混合网页抓取 + 书籍提取工具包，以 Claude Code Skill 形式运行。

### 功能

- **网页搜索** — 免费优先：DuckDuckGo → Exa
- **内容提取** — 多级回退：Tavily（1000次/月）→ Exa → crawl4ai
- **多页爬取** — 基于 crawl4ai
- **Z-Library 下书** — eapi 接口搜索 + agent-browser 处理 JS 反爬下载
- **EPUB 转文本** — 将 `.epub` 文件转换为纯文本

### 安装

```bash
pip install -r requirements.txt
```

如需 Z-Library 下载功能，还需安装 agent-browser：

```bash
npm i -g agent-browser
npx agent-browser install
```

### 使用

#### 网页搜索

```python
from article_extract import web_search

results = web_search("Python asyncio 教程", num_results=5)
for r in results:
    print(f"{r['title']}\n  {r['url']}\n  {r['snippet'][:80]}")
```

```bash
python web_search.py "你的搜索词"
```

#### 内容提取

```python
from article_extract import web_extract

markdown = web_extract("https://example.com/article")
print(markdown)
```

```bash
python web_extract.py https://example.com
```

#### 多页爬取

```python
from article_extract import web_crawl

pages = web_crawl("https://example.com", max_pages=10)
for p in pages:
    print(f"{p['title']}: {len(p['markdown'])} 字符")
```

```bash
python web_crawl.py https://example.com
```

#### Z-Library 下书

```bash
# 第一步：通过 API 搜索
python zlibrary_api.py "反脆弱" --email your@email.com --password pass

# 第二步：用 agent-browser 下载（自动处理 JS 反爬）
npx agent-browser --session-name zlib open "https://zh.zlib.li/dl/HASH_ID"

# 第三步：EPUB 转文本
python epub2txt.py /tmp/book.epub ./output/book.txt
```

#### EPUB 转文本

```bash
python epub2txt.py input.epub output.txt
```

### 配置

通过环境变量设置 API 密钥：

```bash
export EXA_API_KEY="你的 Exa 密钥"
export TAVILY_API_KEY="你的 Tavily 密钥"
export ZLIB_EMAIL="你的邮箱"
export ZLIB_PASSWORD="你的密码"
```

### 回退链路

| 工具 | 优先级 |
|------|--------|
| `web_search` | DDG（免费）→ Exa |
| `web_extract` | Tavily（1000次/月）→ Exa → crawl4ai |
| `web_crawl` | crawl4ai |

### 依赖

`ddgs` `tavily-python` `exa_py` `crawl4ai` `requests` `beautifulsoup4` `ebooklib`

### 许可证

MIT
