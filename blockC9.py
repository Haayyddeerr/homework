from random import *
ch1=randint(1,10)
ch2=randint(1,10)
ch3=randint(1,10)
while not(ch1!=ch2!=ch3):  
    ch1=randint(1,10)
    ch2=randint(1,10)
    ch3=randint(1,10)
a=int(input("a = "))
while not(1<=a<=9):
    a=int(input("a = "))
b=int(input("b = "))
while not(1<=b<=9):
    b=int(input("b = "))
c=int(input("c = "))
while not(1<=c<=9):
    c=int(input("c = "))
if a==ch1 or a==ch2 or a==ch3:
    print(a)
elif b==ch1 or b==ch2 or b==ch3:
    print(b)
elif c==ch1 or c==ch2 or c==ch3:
    print(c)