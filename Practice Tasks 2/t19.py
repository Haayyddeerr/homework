n=int(input())
l=[]
for j in range(n):
    l.append(int(input("int : ")))
nl=[]
nl2=[]
for i in range(len(l)):
    for j in range(len(l)):
        if l[j]>l[j-1]:
            nl.append(l[j-1])