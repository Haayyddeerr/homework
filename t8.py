s=input()
ss=input()
pos=s.find(ss)
if pos==-1:
    print(pos)
else:
    print(f"{pos} \n{s[:pos]} \n{s[pos+len(ss):]}")