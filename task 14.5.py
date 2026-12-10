s=input().split()
count={}
for w in s:
    count[w]=count.get(w, 0)+1
largestv=0
largestn=""
for name,occ in count.items():
    if occ>largestv:
        largestv=occ
        largestn=name
print(f"{largestn} : {largestv}")