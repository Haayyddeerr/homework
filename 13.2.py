records = [('Amina', 82), ('Boris', 57), ('Dina', 91)]
passed = []
for name, score in records:
    if score >= 60:
        passed.append(name)
print('Passed:', passed)
