n = int(input())
grades_by_name = {}
for _ in range(n):
    parts = input().split()
    name = parts[0]
    grades = [int(grade) for grade in parts[1:]]
    grades_by_name[name] = grades
for name, grades in grades_by_name.items():
    if grades:
        print(name, max(grades))
    else:
        print(name, 'No grades')

