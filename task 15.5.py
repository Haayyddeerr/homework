"""Lesson 15.5: calculate an average, handling an empty list safely."""


def average(scores: list[int]) -> float | None:
    """Return the arithmetic mean, or None when there are no scores."""
    if not scores:
        return None
    return sum(scores) / len(scores)


if __name__ == "__main__":
    print(average([80, 100]))
    print(average([]))
