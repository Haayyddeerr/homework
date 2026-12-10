#addition table
for i in range(1,6):
    for j in range(1,6):
        print(f"{i} + {j} = {i+j}")
#number triangle
k=int(input("k = "))
r=""
for i in range(1,k):
    r+=str(i)
    print(r)
#prime
x=int(input("number = "))
while x!=0:
    test=2
    while x%test!=0 and test<x//2:
        test+=1
    print(x,"not prime" if x%test==0 else "prime")
    x=int(input("number = "))
