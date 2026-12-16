required = {word.lower() for word in input().split()}
known = {word.lower() for word in input().split()}
missing = required - known
extra = known - required
print(f"Ready: {required <= known}")
print(f"Missing: {sorted(missing)}")
print(f"Extra: {sorted(extra)}")