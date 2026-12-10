a=input()
b=input()
longest=""
for i in range(len(a)):
    for j in range(i+1,len(a)+1):
        if a[i:j] in b and len(a[i:j])>len(longest):
            longest=a[i:j]
print(longest)