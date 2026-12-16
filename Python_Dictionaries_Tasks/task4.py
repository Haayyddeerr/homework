stock = {'pen': 5, 'book': 3}
product, quantity = input().split()
stock[product] = int(quantity)
stock['pen'] = int(input())
removed = stock.pop('book')
print(removed)
print(stock)

