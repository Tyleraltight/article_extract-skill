"""
epub2txt — Convert EPUB files to plain text.
"""
import sys
import os
import ebooklib
from ebooklib import epub
from bs4 import BeautifulSoup


def convert(epub_path: str, output_path: str | None = None) -> str:
    """Convert an EPUB file to plain text.

    Args:
        epub_path: Path to the .epub file.
        output_path: Path to save the .txt file. If None, returns text without saving.

    Returns:
        The extracted plain text content.
    """
    book = epub.read_epub(epub_path)
    text_parts = []

    for item in book.get_items():
        if item.get_type() == ebooklib.ITEM_DOCUMENT:
            soup = BeautifulSoup(item.get_content(), "html.parser")
            t = soup.get_text(separator="\n")
            if t.strip():
                text_parts.append(t.strip())

    full_text = "\n\n".join(text_parts)

    if output_path:
        os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(full_text)

    return full_text


# ── CLI ───────────────────────────────────────────────────
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python epub2txt.py <input.epub> [output.txt]")
        sys.exit(1)

    epub_path = sys.argv[1]
    out_path = sys.argv[2] if len(sys.argv) > 2 else epub_path.rsplit(".", 1)[0] + ".txt"
    text = convert(epub_path, out_path)
    print(f"Done. {len(text)} chars -> {out_path}")
