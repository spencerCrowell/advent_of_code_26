# part 1: find 3 most common IDs and return their product
# part 2: find 3 least common IDs and return their product

from pathlib import Path
from collections import Counter

# input
file_path = Path("input") / 'day1.txt'
with open(file_path, "r") as f:
    numbers = [int(line) for line in f]

counts = Counter(numbers)

# part 1
top_3 = counts.most_common(3)
top_product = 1
for number, count in top_3:
    top_product *= number

# part 2
least_3 = counts.most_common()[:-4:-1]
least_product = 1
for number, count in least_3:
    least_product *= number

# results
print("Top 3: ", top_product)
print("Least 3: ", least_product)