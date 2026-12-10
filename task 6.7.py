ah=int(input("Arrival Hour : "))
dh=int(input("Departure Hour : "))
rc=(input("Do you have a resident card? "))
if not(0<=ah<=23) or not(0<=dh<=23) or ah>dh:
    print("Invalid")
else:
    h=dh-ah
    if h<=4:
        s=100*(h-1)
    else:
        s=300+(150*(h-4))
    if rc=="yes":
        print(h,"hours  ", s/2)
    else:
        print(h,"hours  ", s)