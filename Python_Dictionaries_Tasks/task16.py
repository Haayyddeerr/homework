a = {'pen': 2, 'book': 1}
b = {'book': 3, 'bag': 5}
c = a.copy()
for product, quantity in b.items():
    c[product] = c.get(product, 0) + quantity
print(c)
print(a)
print(b)

