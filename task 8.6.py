p=input("Passsword :  ")
has_digit=0
has_upper=0
has_symbol=0
for i in range (len(p)):
    if p[i]==" ":
        continue
    else:
        if p[i].isdigit():
            has_digit+=1
        elif p[i].upper()==p[i]:
            has_upper+=1
        else:
            has_symbol+=1
if len(p)>=8 and has_digit!=0 and has_upper!=0 and has_symbol!=0:
    print("strong")
elif (has_digit!=0 and has_upper!=0) or (has_upper!=0 and has_symbol!=0) or (has_symbol!=0 and has_digit!=0):
    print("medium")
else:
    print("weak")