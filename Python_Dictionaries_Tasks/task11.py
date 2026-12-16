n = int(input())
students = {}
for _ in range(n):
    student_id, name, score = input().split()
    students[student_id] = {'name': name, 'score': int(score)}
student_id, new_score = input().split()
if student_id in students:
    students[student_id]['score'] = int(new_score)
else:
    print('Unknown ID')
for key, student in students.items():
    print(key, student['name'], student['score'])

