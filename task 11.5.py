s=input("Sentence : ")
words=s.split()
longest=""
ns=""
for w in words:
    if len(w)>len(longest):
        longest=w
    ns=ns+w[0].upper()+w[1:]+"-"
print("longest : ",longest," ", len(longest))
print(ns[:-1])