#prime pairs
for i in range(2,100):
    test=2
    while (i%test!=0 and test<i//2) and i+2%test!=0 and test<(i+2)//2:
        test+=1
    if i%test!=0 and i+2%test!=0:
        print(i," ",i+2,"prime")
#number pyramid
k=int(input("k = "))
ch="1"
print(f"{ch:^20}")
for i in range(2,k+1):
    ch=str(i)+ch+str(i)
    print(f"{ch:^20}")
