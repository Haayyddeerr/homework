d={"Mia" : [80, 100], "Leo" : [], "Zoe" : [70]}
av=[]
totalscore=0
totalsize=0
for s in d.values():
    if len(s)==0:
        av.append("No grades")
    else:
        x=0
        for i in s:
            x+=i
            totalscore+=i
        av.append(x/len(s))
    totalsize+=len(s)
print(av)
print("overall : ",totalscore/totalsize)