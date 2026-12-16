n = int(input())
revenues = {}
for _ in range(n):
    product, revenue = input().split()
    revenues[product] = int(revenue)
print(sum(revenues.values()))
for product, revenue in revenues.items():
    if revenue > 100:
        print(product)

