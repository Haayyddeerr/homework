students = {}

while True:
    command = input().split()
    action = command[0]

    if action == '0':
        break
    elif action == '1':
        student_id, name = command[1], command[2]
        if student_id in students:
            print('Duplicate ID')
        else:
            students[student_id] = {'name': name, 'grades': []}
    elif action == '2':
        student_id, score = command[1], int(command[2])
        if student_id not in students:
            print('Unknown ID')
        elif not 0 <= score <= 100:
            print('Invalid score')
        else:
            students[student_id]['grades'].append(score)
    elif action == '3':
        student_id = command[1]
        if student_id not in students:
            print('Unknown ID')
        else:
            student = students[student_id]
            grades = student['grades']
            if grades:
                average = sum(grades) / len(grades)
                print(student_id, student['name'], f'{average:.1f}')
            else:
                print(student_id, student['name'], 'No grades')
    else:
        print('Unknown command')

if not students:
    print('No students')
else:
    for student_id, student in students.items():
        grades = student['grades']
        if grades:
            average = sum(grades) / len(grades)
            print(student_id, student['name'], f'{average:.1f}')
        else:
            print(student_id, student['name'], 'No grades')

