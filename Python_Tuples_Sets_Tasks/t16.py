group_a = set(input().split())
group_b = set(input().split())
group_c = set(input().split())
all_three = group_a & group_b & group_c
only_a = group_a - group_b - group_c
print(f"All three: {sorted(all_three)}")
print(f"Only A: {sorted(only_a)}")