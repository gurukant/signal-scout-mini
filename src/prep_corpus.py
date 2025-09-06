import json
from pathlib import Path
import html

RAW_SUB = Path("data_raw/substack.json")
RAW_GH  = Path("data_raw/github.json")
OUT     = Path("data_proc/corpus.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

def clean(x): 
    return " ".join(html.unescape((x or "")).split())

def main():
    corpus = []

    if RAW_SUB.exists():
        subs = json.loads(RAW_SUB.read_text(encoding="utf-8"))
        for s in subs:
            text = f"{s.get('title','')} — {s.get('summary','')}"
            corpus.append({
                "id": s.get("url",""),
                "source": "substack",
                "url": s.get("url",""),
                "title": clean(s.get("title","")),
                "text": clean(text),
                "ts": float(s.get("timestamp", 0)),
                "meta": {k:v for k,v in s.items() if k not in ("summary",)}
            })

    if RAW_GH.exists():
        gh = json.loads(RAW_GH.read_text(encoding="utf-8"))
        for g in gh:
            text = f"{g.get('full_name','')}: {g.get('description','')}"
            corpus.append({
                "id": g.get("url",""),
                "source": "github",
                "url": g.get("url",""),
                "title": clean(g.get("full_name","")),
                "text": clean(text),
                "ts": float(g.get("timestamp", 0)),
                "meta": g
            })

    OUT.write_text(json.dumps(corpus, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"corpus size: {len(corpus)} -> {OUT}")

if __name__ == "__main__":
    main()
