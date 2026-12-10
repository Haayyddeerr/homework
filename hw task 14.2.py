d={"Ann" : 12, "Bob" : 8 , "Cy" : 15}
t=0
top=[]
for n,v in d.items():
    t+=v
    if v>10:
        top.append(n)
print(f"Total : {t} , Top : {top}")