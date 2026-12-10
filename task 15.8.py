def average(scores: list[int]) -> float | None:
    if not scores:
        return None
    return sum(scores) / len(scores)

def summary(scores: list[int]) -> dict[str, int | float | None]:
    return {
        "count": len(scores),
        "average": average(scores),
        "highest": max(scores) if scores else None,
    }
if __name__ == "__main__":
    print(summary([80, 100]))
    print(summary([]))
