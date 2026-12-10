a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
# triangle or not
ok = a > 0 and b > 0 and c > 0 \
     and a + b > c and a + c > b \
     and b + c > a
if not ok:
    print("Not a triangle")
# angles
if ok:
    if a >= b and a >= c:
        longest = a
        x = b
        y = c
    elif b >= a and b >= c:
        longest = b
        x = a
        y = c
    else:
        longest = c
        x = a
        y = b

    if x**2 + y**2 == longest**2:
        print("Right-angled")
    elif x**2 + y**2 > longest**2:
        print("Acute")
    else:
        print("Obtuse")