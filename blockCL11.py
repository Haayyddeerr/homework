n=input("fullname : ")
e=input("email : ")
n=n.strip()
l=n[0].lower()+"."+n[n.find(" ")+1:].lower()
is_valid=e.count("@")==1 and e[e.find("@")+1:].find(".")!=-1
print(f"Login ; {l}")
print(f"Email Valid ; {is_valid}")
if is_valid:
    d=e[e.find("@")+1:]
    print(f"Domain ; {d}")
