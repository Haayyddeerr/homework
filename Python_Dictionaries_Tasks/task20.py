d = {'a': 1, 'b': 2}
view = d.keys()
old_keys = list(d.keys())
new_key, value = input().split()
d[new_key] = int(value)
del d['a']
print(list(view))
print(old_keys)

