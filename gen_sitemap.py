#!/usr/bin/env python3
"""Generate sitemap.xml and robots.txt for the BrickWise static site.

Reads SITE_URL.txt (single source of truth for the site URL) and walks the
site root for every index.html, emitting one <url> per page.
Usage: python3 gen_sitemap.py
"""
import os
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))


def site_url():
    with open(os.path.join(ROOT, "SITE_URL.txt")) as f:
        return f.read().strip().rstrip("/")


def page_urls():
    urls = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        # Skip nothing else lives in this tree; all folders are pages.
        if "index.html" in filenames:
            rel = os.path.relpath(dirpath, ROOT)
            urls.append("" if rel == "." else rel + "/")
    return sorted(urls)


def main():
    base = site_url()
    urls = page_urls()
    today = date.today().isoformat()

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in urls:
        loc = base + "/" + u
        priority = "1.0" if u == "" else ("0.9" if u.count("/") <= 1 else "0.8")
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        lines.append(f"    <lastmod>{today}</lastmod>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write("\n".join(lines) + "\n")

    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"Sitemap: {base}/sitemap.xml\n\nUser-agent: *\nAllow: /\n")

    print(f"Wrote sitemap.xml ({len(urls)} URLs) and robots.txt for {base}")


if __name__ == "__main__":
    main()
