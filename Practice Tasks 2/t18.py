n=int(input())
l=[]
for i in range(n):
    l.append(int(input("int : ")))
x=int(input())
nl=[z for z in l if z!=x]
print(nl)