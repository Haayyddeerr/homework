#age
age=int(input("age : "))
if age<0:
    print("Invalid")
else:
    if age<12:
        print("child")
    elif 12<=age<=17:
        print("teenager")
    elif 18<=age<=64:
        print("adult")
    else:
        print("senior")
#water
w=float(input("water temp :  "))
if w<=0:
    print("ice")
elif 0<w<100:
    print("liquid")
else:
    print("steam")
#exam
t=int(input("Exam score : "))
if not (0<=t<=100) : 
    print("Invalid")
else:
    if t<50:
        print("Fail")
    elif t<70:
        print("Pass")
    elif t<85:
        print("Merit")
    else:
        print("destinction")
#coin
m=int(input("amount of money : "))
if m<0:
    print("Invalid")
else:
    n100 = m // 100
    m %= 100
    n50 = m // 50
    m %= 50
    n10 = m // 10
    m %= 10
    print("100:", n100)
    print("50:", n50)
    print("10:", n10)
    print("Remaining:", m)
#season
mn=int(input("Month Number : "))
if not(1<=mn<=12):
    print("Invalid")
else:
    if 3<=mn<=5:
        print("Spring")
    elif 6<=mn<=8:
        print("Summer")
    elif 9<=mn<=11:
        print("Autumn")
    else:
        print("Winter")
    