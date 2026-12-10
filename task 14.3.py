d={"pen": 5, "book": 0, "bag": 3}
tq=0
n=""
for product, quantity in d.items():
    tq+=quantity
    if quantity==0:
        n+=product+" "
print(d)
print(tq)
print(n)