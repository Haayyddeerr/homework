s=input()
l=s.split(";")
ch=""
for i in l[::-1]:
    i=i.strip()
    if i!="":
        ch+=i+"/"
print(ch[:-1])