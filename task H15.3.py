"""Homework H15.3: create a greeting with a default prefix."""


def greeting(name: str, prefix: str = "Hello") -> str:
    """Return a greeting for name using the supplied prefix."""
    return f"{prefix}, {name}!"


if __name__ == "__main__":
    print(greeting("Mia"))
    print(greeting(name="Mia", prefix="Welcome"))
