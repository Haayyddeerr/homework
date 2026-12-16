n = int(input())
sales = {}
for _ in range(n):
    product, price, quantity = input().split()
    value = int(price) * int(quantity)
    sales[product] = sales.get(product, 0) + value
for product, total in sales.items():
    print(product, total)
print('Total:', sum(sales.values()))

