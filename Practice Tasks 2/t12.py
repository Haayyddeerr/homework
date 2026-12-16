n=int(input())
l=[]
for i in range(n):
    l.append(int(input()))
maxi=0
mini=0
sum=0
for x in l:
    if x>maxi:
        maxi=x
    if x<mini:
        mini=x
    sum+=x
print(f"Sum = {sum} Maximum = {maxi} Minimum = {mini}")