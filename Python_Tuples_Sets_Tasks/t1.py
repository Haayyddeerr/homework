values = [int(value) for value in input().split()]
x, y = values
point = (x, y)
print(f"Point: {point}")
print(f"First: {point[0]}")
print(f"Last: {point[-1]}")
print(f"Reversed: {point[::-1]}")