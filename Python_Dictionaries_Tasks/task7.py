n = int(input())
stock = {}
for _ in range(n):
    product, quantity = input().split()
    stock[product] = int(quantity)
for product in list(stock.keys()):
    if stock[product] == 0:
        del stock[product]
print(stock)

