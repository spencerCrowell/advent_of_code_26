# find 3 most common IDs and return their product

from pathlib import Path
from collections import Counter

file_path = Path("input") / 'day1.txt'
with open(file_path, "r") as f:
    numbers = [int(line) for line in f]

counts = Counter(numbers)
top_3 = counts.most_common(3)

product = 1
for number, count in top_3:
    product *= number

print(product)