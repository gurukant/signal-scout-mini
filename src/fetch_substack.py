import os, json, time, html
from pathlib import Path
import feedparser

FEEDS = [
    "https://noahpinion.substack.com/feed",
    "https://www.experimental-history.com/feed",
    "https://www.latent.space/feed",
]

OUT = Path("data_raw/substack.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

def clean_text(x: str) -> str:
    if not x: return ""
    x = html.unescape(x)
    return " ".join(x.split())

def fetch_feed(url: str):
    d = feedparser.parse(url)
    items = []
    for e in d.entries[:30]:  # take latest ~30 per feed
        items.append({
            "source": "substack",
            "feed": url,
            "title": clean_text(getattr(e, "title", "")),
            "url": getattr(e, "link", ""),
            "summary": clean_text(getattr(e, "summary", "")),
            "published": getattr(e, "published", ""),
            "timestamp": time.mktime(getattr(e, "published_parsed", time.gmtime(0))),
        })
    return items

def main():
    all_items = []
    for f in FEEDS:
        try:
            all_items.extend(fetch_feed(f))
            print(f"OK feed: {f}")
        except Exception as ex:
            print(f"ERR feed: {f} -> {ex}")
    with OUT.open("w", encoding="utf-8") as f:
        json.dump(all_items, f, ensure_ascii=False, indent=2)
    print(f"wrote {len(all_items)} items -> {OUT}")

if __name__ == "__main__":
    main()
