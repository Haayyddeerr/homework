s=input("Sentence :  ")
v="aeuio"
nv=0
nc=0
nd=0
ns=0
for i in range (len(s)):
    if s[i].isdigit():
        nd+=1
    elif s[i]==" ":
        ns+=1
    elif v.find(s[i].lower()):
        nv+=1
    elif s[i].lower().isalpha():
        nc+=1
print(f"in the sentence {s} there are {nc} constants {nv} vowels {nd} digits and {ns} spaces")