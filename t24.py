s=input()
prev=s[0]
res=""
count=0
for i in range(len(s)):
    if s[i]==prev:
        count+=1
    else:
        res+=s[i-1]+str(count)
        prev=s[i]
        count=1
print(res+s[i-1]+str(count))