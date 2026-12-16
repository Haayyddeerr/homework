n = int(input())
routes = set()
for _ in range(n):
    first, second = input().split()
    route = tuple(sorted((first, second)))
    routes.add(route)
print(f"Routes: {sorted(routes)}")
print(f"Duplicates: {n - len(routes)}")