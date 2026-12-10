def with_bonus(scores: list[int], bonus: int) -> list[int]:
    return [min(score + bonus, 100) for score in scores]
if __name__ == "__main__":
    original = [80, 98]
    print(with_bonus(original, 5))
    print("original:", original)
