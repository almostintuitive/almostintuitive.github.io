#!/usr/bin/env python3
"""Bring Let Them Crash posts into the site. Runs before each deploy.

1. Saves posts from the RSS feed to data/newsletter.json, newest first.
   The homepage features the first one.
2. Writes a forwarding page for each post, so almostintuitive.com/letthemcrash/<post>
   leads to Substack and still shows the post's title and image when shared.
   Posts without a page yet are forwarded by the script in layouts/404.html.

If the feed can't be read either way, the saved posts are used and the build carries on.
"""
import html
import json
import pathlib
import re
import shutil
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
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


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; site-build)"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read()


def from_substack():
    for item in ET.fromstring(fetch(SITE + "feed")).iter("item"):
        image = item.find("enclosure")
        yield {
            "title": item.findtext("title"),
            "url": item.findtext("link"),
            "summary": item.findtext("description"),
            "date": parsedate_to_datetime(item.findtext("pubDate")).isoformat(),
            "image": image.get("url") if image is not None else "",
        }


def from_rss2json():
    feed = json.loads(fetch("https://api.rss2json.com/v1/api.json?" + urllib.parse.urlencode({"rss_url": SITE + "feed"})))
    if feed.get("status") != "ok":
        raise ValueError(feed.get("message") or "rss2json could not read the feed")
    for item in feed["items"]:
        enclosure = item.get("enclosure") or {}
        yield {
            "title": item["title"],
            "url": item["link"],
            "summary": item["description"],
            "date": datetime.strptime(item["pubDate"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).isoformat(),
            "image": (enclosure.get("link") if isinstance(enclosure, dict) else "") or item.get("thumbnail"),
        }


def read_feed():
    """Substack refuses GitHub's servers, so rss2json.com reads the feed when it does."""
    errors = []
    for source in (from_substack, from_rss2json):
        try:
            posts = [{key: html.unescape(value or "").strip() for key, value in post.items()} for post in source()]
            posts = [post for post in posts if post["title"] and re.fullmatch(re.escape(SITE) + r"p/[\w-]+", post["url"])]
            if posts:
                print(f"Feed read {source.__name__.replace('_', ' ')}")
                return posts
            errors.append(f"{source.__name__}: no posts")
        except Exception as error:
            errors.append(f"{source.__name__}: {error}")
    raise ValueError("; ".join(errors))


def write_page(folder, post):
    text = {key: html.escape(value) for key, value in post.items()}
    text["image"] = f'<meta property="og:image" content="{text["image"]}">\n' if post["image"] else ""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(PAGE.format(**text), encoding="utf-8")


posts = {post["url"]: post for post in json.loads(DATA.read_text(encoding="utf-8"))["posts"]} if DATA.exists() else {}
try:
    for post in read_feed():
        if not post["image"]:  # rss2json can leave it out
            post["image"] = posts.get(post["url"], {}).get("image", "")
        posts[post["url"]] = post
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
