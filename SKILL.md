---
name: article-extract
description: |
  混合网页抓取与电子书提取工具包。提供多级回退网页搜索（DDG → Exa）、内容提取（Tavily → Exa → crawl4ai）、多页爬取（crawl4ai）、Z-Library 电子书搜索与下载（自动处理 JS 反爬挑战）以及 EPUB 转纯文本功能。
  触发词：搜索网页、提取页面内容、爬取网站、从 zlibrary 下载电子书、转换 epub 为文本等。
allowed-tools: Bash(python*), Bash(pip*), Bash(npx agent-browser:*)
---

# article-extract — 网页抓取与书籍提取技能

混合回退抓取工具包 + Z-Library 电子书免登录下载器。

## 快速开始

```bash
pip install -r requirements.txt
```

## 网页多级回退链路

| 工具 | 优先级链路 |
|------|------------|
| `web_search(query)` | DuckDuckGo（免费）→ Exa |
| `web_extract(url)` | Tavily（1000次/月）→ Exa → crawl4ai |
| `web_crawl(url)` | crawl4ai |

```python
from article_extract import web_search, web_extract, web_crawl

# 搜索 → [{title, url, snippet}]
results = web_search("Python asyncio 教程", num_results=5)

# 提取 → markdown 字符串
content = web_extract("https://example.com/article")

# 爬取 → [{url, title, markdown}]
pages = web_crawl("https://example.com", max_pages=10)
```

### 命令行调用

```bash
python web_search.py "你的搜索词"
python web_extract.py https://example.com
python web_crawl.py https://example.com
```

## Z-Library 电子书下载

### 第一步：通过 API 搜索

```python
from zlibrary_api import ZlibraryAPI

api = ZlibraryAPI(email="your@email.com", password="yourpassword", domain="zh.zlib.li")
api.login()

results = api.search("反脆弱")
for book in results:
    print(f"{book['title']} ({book['extension']}, {book['size']})")
    print(f"  URL: {book['url']}")
```

命令行：

```bash
python zlibrary_api.py "书名" --email your@email.com --password pass
```

### 第二步：通过 agent-browser 下载

Z-Library 下载端点具有 JS 挑战 — 使用 `agent-browser` 自动处理：

```bash
# 首次登录并保存会话
npx agent-browser --session-name zlib open "https://zh.zlib.li"

# 打开下载链接（JS 挑战由浏览器自动处理）
npx agent-browser --session-name zlib open "https://zh.zlib.li/dl/HASH_ID"
```

### 第三步：EPUB 转文本

```python
from epub2txt import convert

text = convert("/path/to/book.epub", "./output.txt")
```

命令行：

```bash
python epub2txt.py /tmp/book.epub ./book_extract/output.txt
```

## 配置

设置环境变量：

```bash
export EXA_API_KEY="你的 Exa 密钥"
export TAVILY_API_KEY="你的 Tavily 密钥"
export ZLIB_EMAIL="你的邮箱"
export ZLIB_PASSWORD="你的密码"
```

## 依赖说明

```bash
pip install -r requirements.txt
```

如需下载 Z-Library，需额外安装 `agent-browser`：

```bash
npm i -g agent-browser
npx agent-browser install
```
