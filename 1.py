import math
from collections import Counter

with open("input.txt") as f:
    text = f.read()

numbers = [int(line) for line in text.splitlines() if line]

counts = Counter(numbers)
sorted_numbers = [num for num, _ in counts.most_common()]

first_3 = math.prod(sorted_numbers[:3])
last_3 = math.prod(sorted_numbers[-3:])

print(f"Part 1: {first_3}")
print(f"Part 2: {last_3}")