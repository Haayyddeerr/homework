d={'tea' : 80, 'cola' : 50, 'beer': 100}
choice=input()
print(d.get(choice) if d.get(choice)!=None else "Not found")