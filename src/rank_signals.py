import json, time
from pathlib import Path

INP = Path("data_proc/clustered.json")
OUT = Path("data_proc/ranked.json")

def norm(x, lo, hi):
    if hi <= lo: return 0.0
    return max(0.0, min(1.0, (x - lo) / (hi - lo)))

def main():
    items = json.loads(INP.read_text(encoding="utf-8"))
    if not items:
        print("No clustered items. Run embed_cluster.py first.")
        return

    # derive simple features
    now = time.time()
    ts_vals = [i.get("ts", 0.0) for i in items]
    len_vals = [len(i.get("text","")) for i in items]
    star_vals = [i.get("meta",{}).get("stars", 0) if i.get("source")=="github" else 0 for i in items]

    lo_ts, hi_ts = min(ts_vals), max(ts_vals)
    lo_len, hi_len = min(len_vals), max(len_vals)
    lo_star, hi_star = min(star_vals), max(star_vals)

    ranked = []
    for i in items:
        rec = i.copy()
        recency = norm(i.get("ts", 0.0), lo_ts, hi_ts)
        richness = norm(len(i.get("text","")), lo_len, hi_len)
        stars = norm(i.get("meta",{}).get("stars", 0) if i.get("source")=="github" else 0, lo_star, hi_star)

        # simple weighted score
        score = 0.45*recency + 0.35*richness + 0.20*stars
        rec["score"] = round(float(score), 4)
        ranked.append(rec)

    # sort by (cluster, score desc)
    ranked.sort(key=lambda r: (r.get("cluster", 0), -r["score"]))

    OUT.write_text(json.dumps(ranked, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"ranked -> {OUT}")

    # print top 3 per cluster
    byc = {}
    for r in ranked:
        byc.setdefault(r["cluster"], []).append(r)
    for c, arr in byc.items():
        print(f"\nCluster {c}:")
        for r in arr[:3]:
            print(f"  {r['source']}: {r['title'][:70]}  score={r['score']}  url={r['url']}")

if __name__ == "__main__":
    main()
