from collections import Counter
from math import prod

with open("1-input.txt", encoding="utf-8") as f:
    counts = Counter(int(line.split()[0]) for line in f)

sorted_ids = counts.most_common()
most_often = prod(key for key, value in sorted_ids[:3])
least_often = prod(key for key, value in sorted_ids[-3:])

print("most often ids:", most_often)
print("least often ids:", least_often)