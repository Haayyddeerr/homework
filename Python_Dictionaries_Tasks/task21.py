a = {'Mon': ['Math'], 'Tue': ['Python']}
b = {day: subjects.copy() for day, subjects in a.items()}
day, subject = input().split()
b[day].append(subject)
print(a)
print(b)

