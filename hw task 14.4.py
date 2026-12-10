d={"Ann": "A", "Bob": "B", "Cy": "A" }
new={}
for n,c in d.items():
    if c not in new:
        new[c]=[]
    new[c].append(n)
print(new)