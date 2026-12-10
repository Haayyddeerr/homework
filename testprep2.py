h=int(input("Hours = "))
is_resident=input("Are you a resident = ")
if h<=0:
    print("Invalid Hours")
else:
    if h==1:
        fee=0
    elif h<=3:
        fee=100*(h-1)
    else:
        fee=200+150*(h-3)
    if is_resident=="yes":
        fee=fee/2
print(f"Fee = {fee:g}")