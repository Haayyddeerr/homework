s=input().lower().split()
counts={}
for ch in s :
    counts[ch]=counts.get(ch,0)+1
print(counts)