names = ['ann', 'bob', 'ann', 'cy', 'bob']
seen = set()
unique_names = []
for name in names:
    if name not in seen:
        seen.add(name)
        unique_names.append(name)
print('Unique names:', unique_names)
