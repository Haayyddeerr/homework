#Fizz
for i in range (1,20):
    if i%3==0:
        print("Fizz")
    else:
        print(i)
#Square
n=int(input("Number : "))
s=0
for i in range(n):
    s+=i**2
if s>(n*(n+1))*(2*n+1)/6:
    print(s,">",(n*(n+1))*(2*n+1)/6)
elif s<(n*(n+1))*(2*n+1)/6:
    print(s,"<",(n*(n+1))*(2*n+1)/6)
else:
    print(s," = ",(n*(n+1))*(2*n+1)/6)
#Reverse
w=input("Word : ")
ch=""
for i in range(len(w)-1,0,-1):
    ch+=w[i]
print(ch)
#Count
s=input("Sentence : ")
l=input("Letter : ")
c=0
for i in range(len(s)):
    if s[i]==l:
        c+=1
print(c)