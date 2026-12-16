points = {'Ann': 12, 'Bob': 8, 'Cy': 12}
print(list(points.keys()))
print(sum(points.values()))
for name, score in points.items():
    if score >= 10:
        print(name, score)

