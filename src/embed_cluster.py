import json
from pathlib import Path
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
import numpy as np

INP = Path("data_proc/corpus.json")
OUT = Path("data_proc/clustered.json")
OUT.parent.mkdir(parents=True, exist_ok=True)

MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_K = 8  # desired upper bound

def choose_k(n):
    # pick a sane k based on corpus size
    if n < 10:  return 2
    if n < 40:  return min(4, n)
    if n < 120: return min(6, n)
    return min(DEFAULT_K, max(2, n // 50))

def main():
    if not INP.exists():
        print("ERROR: data_proc/corpus.json not found. Run prep_corpus.py first.")
        return

    corpus = json.loads(INP.read_text(encoding="utf-8"))
    print(f"Loaded corpus records: {len(corpus)}")
    if not corpus:
        print("ERROR: corpus is empty. Re-run fetch_* and prep_corpus.")
        return

    texts = [ (r.get("text") or "")[:3000] for r in corpus ]
    # filter out completely empty texts
    keep = [i for i,t in enumerate(texts) if t.strip()]
    if not keep:
        print("ERROR: no non-empty texts to embed.")
        return
    texts = [texts[i] for i in keep]
    kept_corpus = [corpus[i] for i in keep]
    print(f"Non-empty texts: {len(texts)}")

    print(f"Loading embedding model: {MODEL} (this may download on first run)")
    model = SentenceTransformer(MODEL)
    X = model.encode(texts, normalize_embeddings=True, convert_to_numpy=True)
    print(f"Embeddings shape: {X.shape}")

    k = choose_k(len(texts))
    print(f"Clustering with k={k}")
    # use integer n_init for compatibility with older sklearn
    km = KMeans(n_clusters=k, n_init=10, random_state=42)
    labels = km.fit_predict(X)

    # write back cluster labels aligned to kept items
    for rec, lab in zip(kept_corpus, labels):
        rec["cluster"] = int(lab)

    # merge back with any dropped (empty) items
    out = kept_corpus
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote clusters -> {OUT} (items: {len(out)})")

if __name__ == "__main__":
    main()