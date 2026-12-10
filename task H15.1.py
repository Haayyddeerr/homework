"""Homework H15.1: convert Fahrenheit to Celsius."""


def to_celsius(fahrenheit: float) -> float:
    """Return the Celsius equivalent of a Fahrenheit temperature."""
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    print(to_celsius(32))
    print(to_celsius(212))
