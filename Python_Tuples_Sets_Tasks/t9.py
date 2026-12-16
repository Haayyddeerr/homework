names = input().split()
seen = set()
unique_in_order = []
for name in names:
    if name not in seen:
        seen.add(name)
        unique_in_order.append(name)
print(f"Unique: {unique_in_order}")
print(f"Original: {names}")