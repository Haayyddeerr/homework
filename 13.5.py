python_club = {'ann', 'bob', 'dan'}
design_club = {'bob', 'eve'}
both = python_club & design_club
python_only = python_club - design_club
either = python_club | design_club
one_club = python_club ^ design_club
design_only = design_club - python_club
print('Both:', sorted(both))
print('Python only:', sorted(python_only))
print('Either:', sorted(either))
print('Exactly one club:', sorted(one_club))
print('Design only:', sorted(design_only))
