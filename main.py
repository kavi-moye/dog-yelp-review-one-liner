"""A dog's one-line Yelp review of living with its human.

Drafts considered:
- Kibble complaints (the stock grumble the brief warns against).
- The half-eaten slipper as a one-star incident (funny, but the dog is the
  culprit, which muddies the reviewer's authority).
- A four-star review: genuine affection, one absurd grievance. The gap
  between "shares fries" and dismissing a 3 a.m. squirrel report is where
  the dog's priorities show.
"""
from pathlib import Path

CANDIDATES = [
    "★★★★☆ Great human: walks me daily and shares his fries, but sings to houseplants, hogs the bed, and calls my urgent 3 a.m. squirrel report “unnecessary.”",
    "★★★☆☆ Adequate staff: dinner is punctual, belly rubs are rationed, and the vacuum — my sworn enemy — gets plugged in like family.",
    "★★★★★ Would live here again: he talks to me like a person, then apologises to the furniture he bumps into, which is exactly my kind of pack.",
]

LIMIT = 199


def score(line: str) -> int:
    """Reward a star rating, specific habits, and a quoted dismissal."""
    points = 4 if line.startswith("★") else 0
    points += sum(2 for detail in ("fries", "houseplants", "squirrel") if detail in line)
    points += 3 if "unnecessary" in line else 0
    return points if len(line) <= LIMIT else -1


def main() -> None:
    best = max(CANDIDATES, key=score)
    assert 1 <= len(best) <= LIMIT and "\n" not in best
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(best + "\n", encoding="utf-8")
    print(best)


if __name__ == "__main__":
    main()
