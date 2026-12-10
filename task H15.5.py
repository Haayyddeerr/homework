def merge_counts(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    combined = a.copy()
    for word, count in b.items():
        combined[word] = combined.get(word, 0) + count
    return combined
if __name__ == "__main__":
    first = {"a": 2, "b": 1}
    second = {"b": 3}
    print(merge_counts(first, second))
    print("inputs:", first, second)
