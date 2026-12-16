n=int(input())
l=[]
for i in range(n):
    l.append(int(input("int : ")))
nl=[x*x for x in l if x>0 and (x*x)%2==0]
print(nl)