"""Simple content-based recommendation system using keyword similarity.

Usage:
 - Interactive: python recommender.py (enter comma-separated interests)
 - Programmatic: import `recommend(preferences, top_n)`
"""
from typing import List, Dict, Any


def _items() -> List[Dict[str, Any]]:
    return [
        {"id": 1, "title": "Dune", "category": "sci-fi", "tags": ["space", "desert", "politics", "epic"]},
        {"id": 2, "title": "The Martian", "category": "sci-fi", "tags": ["space", "survival", "science", "humor"]},
        {"id": 3, "title": "Pride and Prejudice", "category": "romance", "tags": ["romance", "society", "regency", "drama"]},
        {"id": 4, "title": "Neuromancer", "category": "sci-fi", "tags": ["cyberpunk", "ai", "hacking"]},
        {"id": 5, "title": "Sapiens", "category": "non-fiction", "tags": ["history", "science", "anthropology"]},
        {"id": 6, "title": "Interstellar", "category": "sci-fi", "tags": ["space", "time", "family", "epic"]},
        {"id": 7, "title": "The Hobbit", "category": "fantasy", "tags": ["adventure", "dragons", "journey", "epic"]},
        {"id": 8, "title": "Atomic Habits", "category": "self-help", "tags": ["habits", "productivity", "psychology"]},
    ]


def _normalize(tokens: List[str]) -> List[str]:
    return [t.strip().lower() for t in tokens if t.strip()]


# simple synonym/abbreviation map to handle short tokens like 'A', 'B', 'C'
SYNONYMS = {
    "a": ["space", "science"],
    "b": ["epic", "adventure"],
    "c": ["survival", "drama"],
}


def _expand_preferences(prefs: List[str]) -> List[str]:
    """Expand preferences via synonyms and normalization."""
    out = []
    for p in prefs:
        key = p.strip().lower()
        if not key:
            continue
        if key in SYNONYMS:
            out.extend(SYNONYMS[key])
        else:
            out.append(key)
    # deduplicate while preserving order
    seen = set()
    res = []
    for t in out:
        if t not in seen:
            seen.add(t)
            res.append(t)
    return res


def _jaccard(a: set, b: set) -> float:
    if not a and not b:
        return 0.0
    inter = a.intersection(b)
    union = a.union(b)
    return len(inter) / len(union)


def score_item(item: Dict[str, Any], prefs: List[str]) -> float:
    prefs_set = set(_normalize(_expand_preferences(prefs)))
    tags_set = set([t.lower() for t in item.get("tags", [])])
    tag_score = _jaccard(tags_set, prefs_set)
    category_score = 1.0 if item.get("category", "").lower() in prefs_set else 0.0
    return tag_score + 0.25 * category_score


def recommend(preferences: List[str], top_n: int = 5) -> List[Dict[str, Any]]:
    """Return top_n recommended items for given list of `preferences` (strings).

    The function returns a list of items with an added `score` field.
    """
    items = _items()
    scored = []
    for it in items:
        sc = score_item(it, preferences)
        if sc > 0:
            copy = dict(it)
            copy["score"] = round(sc, 3)
            scored.append(copy)
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_n]


def format_recommendations(recs: List[Dict[str, Any]]) -> str:
    if not recs:
        return "No recommendations found for those preferences."
    lines = []
    for r in recs:
        lines.append(f"- {r['title']} ({r['category']}) — score: {r['score']} — tags: {', '.join(r['tags'])}")
    return "\n".join(lines)


def run_interactive():
    print("Enter your interests or choices as comma-separated keywords (e.g. 'space, survival, ai')")
    raw = input("Preferences: ")
    prefs = [p.strip() for p in raw.split(",") if p.strip()]
    recs = recommend(prefs, top_n=5)
    print("\nRecommended items:")
    print(format_recommendations(recs))


if __name__ == '__main__':
    run_interactive()
