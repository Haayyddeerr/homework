n = int(input())
grades_by_name = {}
all_grades = []
for _ in range(n):
    parts = input().split()
    name = parts[0]
    grades = [int(grade) for grade in parts[1:]]
    grades_by_name[name] = grades
    all_grades.extend(grades)
for name, grades in grades_by_name.items():
    if grades:
        print(name, f'{sum(grades) / len(grades):.1f}')
    else:
        print(name, 'No grades')
if all_grades:
    print('Overall:', f'{sum(all_grades) / len(all_grades):.1f}')
else:
    print('Overall: No grades')

