def average(scores: list[int]) -> float | None:
    if not scores:
        return None
    return sum(scores) / len(scores)
if __name__ == "__main__":
    print(average([80, 100]))
    print(average([]))
