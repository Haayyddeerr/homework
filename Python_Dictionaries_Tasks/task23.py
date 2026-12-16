words = input().split()
groups = {}
for word in words:
    key = tuple(sorted(word))
    if key not in groups:
        groups[key] = []
    groups[key].append(word)
for group in groups.values():
    if len(group) >= 2:
        print(group)

