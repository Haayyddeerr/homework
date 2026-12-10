text = 'red blue red green blue'
words = text.split()
unique_words = set(words)
print('Total words:', len(words))
print('Distinct count:', len(unique_words))
print('Alphabetical distinct words:', sorted(unique_words))
