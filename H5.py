first_text = 'python makes code clear'
second_text = 'clear code helps teams'
first_words = set(first_text.lower().split())
second_words = set(second_text.lower().split())
shared = first_words & second_words
combined = first_words | second_words
if len(combined) == 0:
    score = 100.0
else:
    score = 100 * len(shared) / len(combined)
print('Common words:', sorted(shared))
print('Score:', round(score, 1), '%')
