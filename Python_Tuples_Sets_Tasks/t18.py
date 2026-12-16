n=int(input())
values=[]
for i in range(n):
    values.append(tuple(input().split()))
maxd=0
farthest=""
for name,x,y in values:
    if abs(int(x))+abs(int(y))>maxd:
        maxd=abs(int(x))+abs(int(y))
        farthest=name
print(f"Farthest : {farthest}\nDistance : {maxd}")