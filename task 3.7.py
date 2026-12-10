age=int(input("age =  "))
is_student=bool(input("are you a student? (yes/no)"))
print("student = ",is_student,"  Discount = ",is_student or age>18 or age<65)