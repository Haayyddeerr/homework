s=input("Sentence :  ")
nl=0
nd=0
no=0
w=1
a=""
e=""
xi=""
o=""
u=""
aux=""
longest=""
for i in range (len(s)):
    aux+=s[i]
    if s[i].isdigit():
        nd+=1
    elif s[i]==" ":
        no+=1
        w+=1
        aux=""
    elif s[i].lower().isalpha():
        nl+=1
        if s[i].lower()=="a":
            a+="*"
        elif s[i].lower()=="e":
            e+="*"
        elif s[i].lower()=="i":
            xi+="*"
        elif s[i].lower()=="o":
            o+="*"
        elif s[i].lower()=="u":
            u+="*"
    else:
        no+=1
    if aux>longest:
        longest=aux
print(f"Characters : {len(s)}")
print(f"Letters : {nl} Digits : {nd} Others: {no}")
print(f"Words : {w}")
print(f"a : {a}")
print(f"e : {e}")
print(f"i : {xi}")
print(f"o : {o}")
print(f"u : {u}")
print(f"Longest : {longest} ({len(longest)})")