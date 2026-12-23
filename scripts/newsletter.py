#!/usr/bin/env python3
"""Bring Let Them Crash posts into the site. Runs before each deploy.

1. Saves posts from the RSS feed to data/newsletter.json, newest first.
   The homepage features the first one.
2. Writes a forwarding page for each post, so almostintuitive.com/letthemcrash/<post>
   leads to Substack and still shows the post's title and image when shared.
   Posts without a page yet are forwarded by the script in layouts/404.html.

If the feed can't be read, the saved posts are used and the build carries on.
"""
import html
import json
import pathlib
import re
import shutil
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

SITE = "https://letthemcrash.substack.com/"
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "newsletter.json"
PAGES = ROOT / "static" / "letthemcrash"  # generated, not committed

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="canonical" href="{url}">
<meta name="description" content="{summary}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Let Them Crash">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{summary}">
<meta property="og:url" content="{url}">
{image}<meta name="twitter:card" content="summary_large_image">
<script>location.replace(document.querySelector('link[rel=canonical]').href + location.search + location.hash)</script>
<noscript><meta http-equiv="refresh" content="0;url={url}"></noscript>
</head>
<body><p>Continue to <a href="{url}">{title}</a></p></body>
</html>
"""


def read_feed():
    request = urllib.request.Request(SITE + "feed", headers={"User-Agent": "Mozilla/5.0 (compatible; site-build)"})
    with urllib.request.urlopen(request, timeout=20) as response:
        root = ET.fromstring(response.read())
    posts = []
    for item in root.iter("item"):
        get = lambda tag: html.unescape(item.findtext(tag) or "").strip()
        if get("title") and re.fullmatch(re.escape(SITE) + r"p/[\w-]+", get("link")):
            image = item.find("enclosure")
            posts.append({
                "title": get("title"),
                "url": get("link"),
                "summary": get("description"),
                "date": parsedate_to_datetime(get("pubDate")).isoformat(),
                "image": image.get("url", "") if image is not None else "",
            })
    if not posts:
        raise ValueError("no posts in the feed")
    return posts


def write_page(folder, post):
    text = {key: html.escape(value) for key, value in post.items()}
    text["image"] = f'<meta property="og:image" content="{text["image"]}">\n' if post["image"] else ""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(PAGE.format(**text), encoding="utf-8")


posts = {post["url"]: post for post in json.loads(DATA.read_text(encoding="utf-8"))["posts"]} if DATA.exists() else {}
try:
    posts.update({post["url"]: post for post in read_feed()})
except Exception as error:
    # ::warning:: shows up on the GitHub Actions run page
    print(f"::warning::Using the saved newsletter posts, feed not read: {error}")

posts = sorted(posts.values(), key=lambda post: post["date"], reverse=True)
DATA.write_text(json.dumps({"posts": posts}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

shutil.rmtree(PAGES, ignore_errors=True)
write_page(PAGES, {
    "title": "Let Them Crash", "url": SITE, "date": "", "image": posts[0]["image"] if posts else "",
    "summary": "Distributed systems, their history, and the things we still haven’t figured out.",
})
for post in posts:
    slug = post["url"].rsplit("/", 1)[1]
    write_page(PAGES / slug, post)
    write_page(PAGES / "p" / slug, post)  # so a pasted Substack path works too
print(f"{len(posts)} posts, latest: {posts[0]['title']}")
