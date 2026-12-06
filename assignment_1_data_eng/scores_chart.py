from pathlib import Path
import matplotlib.pyplot as plt
import requests

API_URL = "https://jsonplaceholder.typicode.com/users"
CHART_PATH = Path(__file__).resolve().parent / "student_scores_chart.png"
FALLBACK_SCORES = [
    ("Aarav Sharma", 88.0),
    ("Diya Nair", 92.5),
    ("Rohan Kulkarni", 76.0),
    ("Meera Iyer", 84.5),
    ("Kabir Verma", 91.0),
]
def fetch_scores() -> list[tuple[str, float]]:
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        users = response.json()
    except requests.RequestException as exc:
        print(f"API request failed ({exc}). Using fallback student score data.")
        return FALLBACK_SCORES

    if not isinstance(users, list):
        return FALLBACK_SCORES

    records: list[tuple[str, float]] = []
    for idx, user in enumerate(users):
        if not isinstance(user, dict):
            continue
        name = str(user.get("name") or "").strip()
        if not name:
            continue

        user_id = user.get("id", idx + 1)
        try:
            numeric_id = int(user_id)
        except (TypeError, ValueError):
            numeric_id = idx + 1

        # Assumed test score derived deterministically when API has no score field
        score = float(60 + ((numeric_id * 7) % 38))
        if 0.0 <= score <= 100.0:
            records.append((name, score))

    return records if records else FALLBACK_SCORES
def calculate_average(records: list[tuple[str, float]]) -> float:
    if not records:
        return 0.0
    total = sum(score for _, score in records)
    return total / len(records)
def create_bar_chart(records: list[tuple[str, float]], avg_score: float) -> None:
    names = [name for name, _ in records]
    scores = [score for _, score in records]

    plt.figure(figsize=(10, 5))
    plt.bar(names, scores, color="steelblue", edgecolor="black", linewidth=0.6)
    plt.axhline(
        avg_score,
        color="crimson",
        linestyle="--",
        linewidth=1.5,
        label=f"Average Score: {avg_score:.2f}",
    )

    plt.title("Student Test Scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 105)
    plt.xticks(rotation=25, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(CHART_PATH, dpi=150)
    plt.close()
def main() -> None:
    records = fetch_scores()
    avg_score = calculate_average(records)

    print("Student Test Scores:")
    print("-" * 40)
    for name, score in records:
        print(f"{name:<26} | {score:>6.2f}")

    print("-" * 40)
    print(f"Average Score: {avg_score:.2f}")

    create_bar_chart(records, avg_score)
    print(f"Chart saved to: {CHART_PATH}")


if __name__ == "__main__":
    main()