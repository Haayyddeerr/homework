def greeting(name: str, prefix: str = "Hello") -> str:
    return f"{prefix}, {name}!"
if __name__ == "__main__":
    print(greeting("Mia"))
    print(greeting(name="Mia", prefix="Welcome"))
