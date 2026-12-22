# -*- coding: utf-8 -*-
"""
Zero-Token Weekly SEO & Search Crawler Ping Script (wezip.co.kr)
Runs on GitHub Actions or local PC without any LLM API tokens.
1. Reads all live clean URLs from sitemap.xml.
2. Sends IndexNow ping (Bing, Naver Yeti, ChatGPT Search).
3. Sends WebSub / PubSubHubbub ping for rss.xml (Google & RSS aggregators).
"""

import json
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITEMAP_PATH = ROOT / "sitemap.xml"
INDEXNOW_KEY = "wezip2026indexnowkey8f9a2b3c4d5e"


def main() -> int:
    tree = ET.parse(SITEMAP_PATH)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [el.text.strip() for el in tree.getroot().findall("sm:url/sm:loc", ns) if el.text]

    # Prioritize core calculators + top 20 latest guides (IndexNow accepts up to 10,000 URLs)
    payload = {
        "host": "wezip.co.kr",
        "key": INDEXNOW_KEY,
        "keyLocation": f"https://wezip.co.kr/{INDEXNOW_KEY}.txt",
        "urlList": urls,
    }
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        print(f"[IndexNow] HTTP {resp.status} ({len(urls)} URLs submitted)")

    # WebSub / PubSubHubbub ping for RSS feed
    form_data = urllib.parse.urlencode(
        {"hub.mode": "publish", "hub.url": "https://wezip.co.kr/rss.xml"}
    ).encode("utf-8")
    ws_req = urllib.request.Request(
        "https://pubsubhubbub.appspot.com/",
        data=form_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(ws_req, timeout=15) as ws_resp:
            print(f"[WebSub] HTTP {ws_resp.status} (rss.xml pinged)")
    except Exception as exc:
        print(f"[WebSub] Warning: {exc}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
