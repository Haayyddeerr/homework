prices = {'tea': 80, 'coffee': 120, 'water': 0}
product = input()
if product in prices:
    print(prices[product])
else:
    print('Not found')

