#B1
l=["Hayder","Rayen","Adam","Yassine"]
nl=[n for n in l if len(n)>=5]
print(nl)
#B2
l1=[1,4,6,8,9]
l2=[2,5,7,10,12]
res=[]
i,j=0,0
while i<len(l1) and j<len(l2):
    if l1[i]<l2[j] or j>len(l1):
        res.append(l1[i])
        i+=1
    else:
        res.append(l2[j])
        j+=1
while i<len(l1):
    res.append(l1[i])
    i+=1
while j<len(l2):
    res.append(l2[j])
    j+=1
print(res)
