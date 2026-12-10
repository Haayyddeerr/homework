"""Lesson 15.7: add a bonus to scores without mutating the input list."""


def with_bonus(scores: list[int], bonus: int) -> list[int]:
    """Return new scores with bonus added and each result capped at 100."""
    return [min(score + bonus, 100) for score in scores]


if __name__ == "__main__":
    original = [80, 98]
    print(with_bonus(original, 5))
    print("original:", original)
