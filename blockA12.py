#A1
l=[]
count=0
for i in range(5) :
    l.append(int(input()))
    count+=l[i]
l.sort()
print(l[0],l[-1],count)
#A2
l=[1,-5,3,84,-150,-20]
for i in range(len(l)):
    if l[i]<0:
        l[i]=0
print(l)
#A3
l1=[1,-5,3,84,-150,-20]
l2=l1[::-1]
print(f"Normal : {l1} \n Reversed : {l2}")