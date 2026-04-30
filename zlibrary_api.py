"""
Z-Library API — Search and download books via eapi.
Download uses agent-browser for JS-protected endpoints.
Based on bipinkrish/Zlibrary-API (MIT License).
"""
import requests
import json
import sys
import os
import argparse


class ZlibraryAPI:
    """Z-Library eapi client."""

    def __init__(self, email: str = None, password: str = None, domain: str = "zh.zlib.li"):
        self.email = email
        self.password = password
        self.domain = domain
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        })
        self.remix_userid = None
        self.remix_userkey = None
        self.logged_in = False

    def _post(self, path: str, data: dict = None) -> dict:
        resp = self.session.post(f"https://{self.domain}{path}", data=data)
        resp.raise_for_status()
        return resp.json()

    def _get(self, path: str, params: dict = None) -> dict:
        resp = self.session.get(f"https://{self.domain}{path}", params=params)
        resp.raise_for_status()
        return resp.json()

    def login(self) -> dict:
        """Login to Z-Library."""
        result = self._post("/eapi/user/login", {
            "email": self.email,
            "password": self.password,
        })
        if not result.get("success"):
            raise RuntimeError(f"Login failed: {result}")
        self.remix_userid = str(result["user"]["id"])
        self.remix_userkey = result["user"]["remix_userkey"]
        self.session.cookies.set("remix_userid", self.remix_userid)
        self.session.cookies.set("remix_userkey", self.remix_userkey)
        self.logged_in = True
        return result

    def search(self, query: str, page: int = 1, limit: int = 10) -> list[dict]:
        """Search for books. Returns list of book dicts."""
        if not self.logged_in:
            self.login()
        result = self._post("/eapi/book/search", {
            "message": query,
            "page": page,
            "limit": limit,
        })
        books = result.get("books", [])
        return [
            {
                "id": b.get("id"),
                "hash": b.get("hash"),
                "title": b.get("title", ""),
                "author": b.get("author", ""),
                "year": b.get("year", ""),
                "extension": b.get("extension", ""),
                "size": b.get("filesizeString", ""),
                "cover": b.get("cover", ""),
                "url": f"https://{self.domain}/dl/{b.get('hash', '')}",
            }
            for b in books
        ]

    def get_download_url(self, book: dict) -> str:
        """Get the download page URL for a book (use with agent-browser)."""
        return book.get("url", f"https://{self.domain}/dl/{book.get('hash', '')}")

    def get_profile(self) -> dict:
        """Get user profile including download limits."""
        if not self.logged_in:
            self.login()
        return self._get("/eapi/user/profile")

    def get_downloads_left(self) -> int:
        """Get remaining downloads for today."""
        profile = self.get_profile()
        user = profile.get("user", {})
        return user.get("downloads_limit", 10) - user.get("downloads_today", 0)


# ── CLI ───────────────────────────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Z-Library search & get download URL")
    parser.add_argument("query", help="Book title or search query")
    parser.add_argument("--email", default=os.getenv("ZLIB_EMAIL"), help="Z-Library email")
    parser.add_argument("--password", default=os.getenv("ZLIB_PASSWORD"), help="Z-Library password")
    parser.add_argument("--domain", default="zh.zlib.li", help="Z-Library mirror domain")
    parser.add_argument("--limit", type=int, default=5, help="Max results")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    if not args.email or not args.password:
        print("Error: --email and --password required (or set ZLIB_EMAIL/ZLIB_PASSWORD env vars)")
        sys.exit(1)

    api = ZlibraryAPI(email=args.email, password=args.password, domain=args.domain)
    api.login()
    print(f"Downloads left today: {api.get_downloads_left()}")

    results = api.search(args.query, limit=args.limit)

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for i, b in enumerate(results):
            print(f"\n[{i+1}] {b['title']}")
            print(f"    Author: {b['author']}")
            print(f"    Year: {b['year']} | Format: {b['extension']} | Size: {b['size']}")
            print(f"    Download URL: {b['url']}")
