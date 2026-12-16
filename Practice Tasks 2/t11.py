n=int(input())
l=[]
nl=[]
nl2=[]
for i in range(n):
    l.append(int(input("int : ")))
for x in l:
    if x>0:
        nl.append(x)
    else:
        nl.append(0)
for x in nl:
    if x!=0 and not(x in nl2) :
        nl2.append(x)
nl3=sorted(nl2)
print(f"{nl}\n{nl2}\n{nl3}\n{l}")