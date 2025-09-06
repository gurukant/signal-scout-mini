import os, json, time
from pathlib import Path
import requests

KEYWORDS = ["RAG", "vector database", "agent", "retrieval", "embedding"]
PER_KEYWORD = 10  # keep low to avoid rate limits

OUT = Path("data_raw/github.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

GH = "https://api.github.com/search/repositories"
TOKEN = os.getenv("GITHUB_TOKEN")  # optional: to raise rate limit

def search_kw(kw: str):
    q = f"{kw} in:name,description,readme"
    params = {"q": q, "sort": "updated", "order": "desc", "per_page": PER_KEYWORD}
    headers = {"Accept": "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    r = requests.get(GH, params=params, headers=headers, timeout=30)
    if r.status_code == 403:
        raise RuntimeError("Rate limited by GitHub API. Set GITHUB_TOKEN environment variable.")
    r.raise_for_status()
    return r.json().get("items", [])

def main():
    seen = set()
    rows = []
    for kw in KEYWORDS:
        try:
            items = search_kw(kw)
            for it in items:
                fid = it["full_name"]
                if fid in seen: 
                    continue
                seen.add(fid)
                rows.append({
                    "source": "github",
                    "keyword": kw,
                    "full_name": it["full_name"],
                    "url": it["html_url"],
                    "description": it.get("description") or "",
                    "stars": it.get("stargazers_count", 0),
                    "updated_at": it.get("updated_at", ""),
                    "timestamp": time.time()  # now (GitHub ISO can be parsed later if needed)
                })
            print(f"OK keyword: {kw} -> {len(items)}")
        except Exception as ex:
            print(f"ERR keyword: {kw} -> {ex}")

    with OUT.open("w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    print(f"wrote {len(rows)} repos -> {OUT}")

if __name__ == "__main__":
    main()
