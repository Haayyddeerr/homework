d1={"a":2,"b":1}
d2={"b":3,"c":5}
new=d1.copy()
for n,v in d2.items():
    new[n]=new.get(n,0)+v
print(new)