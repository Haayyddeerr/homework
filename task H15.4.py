def is_prime(n: int) -> bool:
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True
if __name__ == "__main__":
    for value in (2, 1, 9):
        print(f"{value} -> {is_prime(value)}")
