def to_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9
if __name__ == "__main__":
    print(to_celsius(32))
    print(to_celsius(212))
