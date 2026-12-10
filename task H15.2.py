"""Homework H15.2: count positive numbers in a sequence."""


def count_positive(nums: list[int | float]) -> int:
    """Return how many values in nums are greater than zero."""
    return sum(1 for number in nums if number > 0)


if __name__ == "__main__":
    print(count_positive([-1, 0, 3, 5]))
    print(count_positive([]))
