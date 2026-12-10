a = {'python', 'git', 'sql'}
b = {'git', 'sql', 'linux'}
c = {'git', 'web'}
shared_by_all = a & b & c
only_in_a = a - b - c
print('Shared by all three:', sorted(shared_by_all))
print('Only in a:', sorted(only_in_a))
