day=int(input("day =  "))
month=int(input("month =  "))
year=int(input("year =  "))
leap=year%4==0 and year%100!=0 or year%400==0
if not(1<=month<=12):
    test="Invalid"
else:
    if (month in {4, 6, 9, 11} and day>30) or day>31 or day<=0 :
        test="Invalid"
    elif (not leap and month==2 and day>28) or (leap and month==2 and day>29) :
        test="Invalid"
    else:
        test="Valid"
print(test)