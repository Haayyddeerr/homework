s=input().strip()
l=s.split(";")
for i in l:
    print(i[:i.find("=")].strip()+": "+i[i.find("=")+1:].strip().replace("_"," "))