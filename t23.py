s=input()
l=s.split()
largest=""
occ=0
for i in l:
    if s.count(i)>occ:
        largest=i
        occ=s.count(i)
print(f"{largest} {occ}")