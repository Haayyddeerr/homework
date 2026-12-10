a=input()
b=input()
c=""
i=0
while a.find(c)==b.find(c):
    c+=a[i]
    i+=1
print(c[:-1])