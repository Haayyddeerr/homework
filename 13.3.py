records = [('Amina', 82), ('Boris', 57), ('Dina', 91)]
if len(records) == 0:
    print('No records.')
else:
    best_name, best_score = records[0]
    for name, score in records[1:]:
        if score > best_score:
            best_name, best_score = name, score
    print('Best:', best_name, best_score)