text_a = {word.lower() for word in input().split()}
text_b = {word.lower() for word in input().split()}
common = text_a & text_b
combined = text_a | text_b
overlap = 100.0 if not combined else 100 * len(common) / len(combined)
print(f"Common: {sorted(common)}")
print(f"Overlap: {overlap:.1f}%")