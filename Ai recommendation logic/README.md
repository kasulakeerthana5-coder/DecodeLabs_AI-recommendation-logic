# Simple Recommendation System

This small project demonstrates a simple content-based recommender built with plain Python.

Files added:
- `recommender.py` — core logic (interactive + programmatic API)
- `demo.py` — non-interactive demo runner

How it works
- User supplies keywords/interests (comma-separated).
- The system matches keywords against item tags and categories using Jaccard similarity.
- Items are scored and top-ranked recommendations are returned.

Quick start

Run the demo (no input required):

```powershell
python demo.py
```

Run interactively:

```powershell
python recommender.py
# then enter: space, ai, survival
```

Next steps (suggested)
- Add more items or load from JSON/CSV.
- Improve scoring (TF-IDF, weighted tags, or use embeddings).
- Add unit tests and a small web UI.
