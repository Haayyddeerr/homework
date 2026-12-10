#taxi
d = float(input("Distance (km): "))
h = int(input("Time (0-23): "))
if d < 0:
    print("Invalid")
else:
    f = 100 + 20 * d
    if h >= 22 or h < 5:
        f *= 1.5
    if f < 150:
        f = 150
    print("Fare:", f)
#speeding
s = int(input("Speed: "))
l = int(input("Limit: "))
diff = s - l
if diff <= 0:
    print("No fine")
elif diff <= 20:
    print("Fine: 500")
elif diff <= 40:
    print("Fine: 1500")
else:
    print("Fine: 5000")
    print("Licence suspended")
#quadrant
x = float(input("x: "))
y = float(input("y: "))

if x == 0 and y == 0:
    print("Origin")
elif x == 0:
    print("Y-axis")
elif y == 0:
    print("X-axis")
elif x > 0 and y > 0:
    print("Quadrant I")
elif x < 0 and y > 0:
    print("Quadrant II")
elif x < 0 and y < 0:
    print("Quadrant III")
else:
    print("Quadrant IV")