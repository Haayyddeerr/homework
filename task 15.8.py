"""Lesson 15.8: summarize a list of scores using the average helper."""


def average(scores: list[int]) -> float | None:
    """Return the arithmetic mean, or None when there are no scores."""
    if not scores:
        return None
    return sum(scores) / len(scores)


def summary(scores: list[int]) -> dict[str, int | float | None]:
    """Return the count, average, and highest score (None when empty)."""
    return {
        "count": len(scores),
        "average": average(scores),
        "highest": max(scores) if scores else None,
    }


if __name__ == "__main__":
    print(summary([80, 100]))
    print(summary([]))
