n=int(input())
l=[]
nl=[]
for i in range(n):
    l.append(int(input("int : ")))
for i in range(1,len(l)):
    for j in range(i,len(l)):
        if l[j]==l[j-1]:
            nl.append()