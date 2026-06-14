"""Demo runner for the recommender that runs a non-interactive example."""
from recommender import recommend, format_recommendations


def main():
    # Example preferences to demonstrate output without interactive input
    sample_prefs = ["space", "survival", "epic"]
    recs = recommend(sample_prefs, top_n=5)
    print("Preferences:", sample_prefs)
    print("\nRecommendations:")
    print(format_recommendations(recs))


if __name__ == '__main__':
    main()
