#sentence
s=input("sentence : ")
words=s.split(" ")
wv=0
for w in words:
    if w[0] in {"a","e","u","i","o"}:
        wv+=1
words=words[::-1]
print("number of vowels : ",wv)
print("sentence inversed : "," ".join(words))
#position
st=input("sentence : ")
sub=input("sub str : ")
occ=[]
pos=0
while True:
    pos=st.find(sub,pos)
    if pos==-1:
        break        
    occ.append(pos)
    pos+=len(sub)
print(occ," ",len(occ))