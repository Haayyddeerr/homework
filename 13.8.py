raw = [' Python ', 'SQL', 'python', '', '  ', ' Git']
words = {word.strip().lower() for word in raw if word.strip()}
print('Words:', sorted(words))
print('Count:', len(words))
