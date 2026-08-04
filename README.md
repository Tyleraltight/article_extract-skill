# article-extract

> 网页抓取频繁受限？一键赋予 AI 从免费搜索、智能回退提取到绕过反爬下载 Z-Library 电子书的全套能力。
> One-stop solution for web search, content extraction, and Z-Library book downloading with automatic fallbacks.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/Tyleraltight/article_extract-skill?style=flat-square)](https://github.com/Tyleraltight/article_extract-skill/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Tyleraltight/article_extract-skill?style=flat-square)](https://github.com/Tyleraltight/article_extract-skill/network/members)
[![Last Commit](https://img.shields.io/github/last-commit/Tyleraltight/article_extract-skill?style=flat-square)](https://github.com/Tyleraltight/article_extract-skill/commits/main)

**[中文](#中文) | [English](#english)**

---

<a name="中文"></a>
## 中文

### 💡 核心亮点

- **智能搜索回退**：DuckDuckGo（免费优先）→ Exa API
- **内容抽取回退**：Tavily（免费1000次/月）→ Exa → crawl4ai 本地渲染
- **Z-Library 电子书下载**：API 搜索 + `agent-browser` 自动绕过 Cloudflare/JS 验证码
- **EPUB 解析**：一键解包 `.epub` 电子书转换为纯 Markdown/Text

### 📦 一键安装

使用 `npx skills` 直接安装到你的 Agent 工具库：

```bash
npx skills add Tyleraltight/article_extract-skill
```

### 📋 前置条件

使用前请确认以下环境依赖：

- [ ] Python 3.8+ 已安装 (`python3 --version`)
- [ ] 已安装基础依赖包：`pip install -r requirements.txt`
- [ ] *(可选)* 电子书下载所需 `agent-browser`：`npm i -g agent-browser && npx agent-browser install`
- [ ] *(可选)* 配置 API Key 环境变量：
  ```bash
  export TAVILY_API_KEY="your-key"
  export EXA_API_KEY="your-key"
  ```

### 💬 自然语言使用示例

在 AI 终端中直接对 Agent 表达：

- 🔍 `"帮我搜索 Python asyncio 的最佳实践教程"`
- 📄 `"提取这个网页的正文并整理为 Markdown：https://example.com/article"`
- 📚 `"在 Z-Library 搜索《反脆弱》并下载 epub 电子书"`
- 📝 `"将 /tmp/book.epub 转换成纯文本"`

### ❓ 常见问题 (Troubleshooting)

| 问题现象 | 可能原因 | 解决办法 |
|---------|---------|---------|
| `Tavily extract failed` | API 配额耗尽或未配置密钥 | 自动降级为 Exa/crawl4ai，或设置 `export TAVILY_API_KEY="your_key"` |
| Z-Library 下载假死/提示挑战 | 遇到 Cloudflare 或 JS 反爬人机验证 | 确保已安装 `agent-browser`，使用 `npx agent-browser open <url>` 手动完成一次验证 |
| `epub2txt` 找不到文件 | 文件路径包含中文特殊字符或相对路径不准确 | 建议传入绝对路径，例如 `/Users/name/downloads/book.epub` |

---

<a name="english"></a>
## English

### 💡 Features

- **Hybrid Web Search**: Free DuckDuckGo search with automatic fallback to Exa API.
- **Content Extraction**: Tavily (1000 free/mo) → Exa → crawl4ai (local browser render).
- **Z-Library Downloader**: EAPI search + `agent-browser` for bypassing Cloudflare & JS challenges.
- **EPUB Parser**: Convert `.epub` files to structured plain text or Markdown.

### 📦 Installation

```bash
npx skills add Tyleraltight/article_extract-skill
```

### 📋 Prerequisites

- [ ] Python 3.8+ (`python3 --version`)
- [ ] Install requirements: `pip install -r requirements.txt`
- [ ] *(Optional)* Install `agent-browser` for Z-Library: `npm i -g agent-browser && npx agent-browser install`

### 💬 Usage Examples

- *"Search the web for latest React 19 server actions guidance"*
- *"Extract article content from https://example.com/blog"*
- *"Search Z-Library for 'Antifragile' and download the epub"*
