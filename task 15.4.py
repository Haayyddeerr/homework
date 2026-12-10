def is_valid_score(score: int) -> bool:
    return 0 <= score <= 100
if __name__ == "__main__":
    for value in (0, 100, -1, 101):
        print(f"{value} -> {is_valid_score(value)}")
