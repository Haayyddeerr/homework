values = [int(value) for value in input().split()]
x, y, dx, dy = values
original = (x, y)
moved = (x + dx, y + dy)
print(f"Original: {original}")
print(f"Moved: {moved}")