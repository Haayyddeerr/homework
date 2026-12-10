a = {'ann', 'bob'}
b = {'bob', 'cy'}
c = {'bob', 'dan'}
exactly_one = (a - b - c) | (b - a - c) | (c - a - b)
all_three = a & b & c
print('Exactly one:', sorted(exactly_one))
print('All three:', sorted(all_three))
