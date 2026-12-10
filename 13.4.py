visits = ['ann', 'bob', 'ann', 'eve', 'bob']
people = set(visits)
extra_visits = len(visits) - len(people)
print('Visits:', len(visits))
print('Distinct people:', len(people))
print('Extra repeat visits:', extra_visits)
print('Sorted names:', sorted(people))
