import heapq
import math
from pathlib import Path

# Read input
input_path = Path(__file__).with_name("input.txt")
text = input_path.read_text(encoding="utf-8")
numbers = [int(x) for x in text.split()]

print("Number of elements:", len(numbers))
print("First 10 elements:", numbers[:10])

# Count frequencies，定义了一个叫做counter的字典，用于存储每个数字出现的次数
counter = {}

for number in numbers:
    if number in counter:
        counter[number] += 1
    else:
        counter[number] = 1

# Find the three most frequent numbers
result = heapq.nsmallest(
    3,
    counter.items(),
    key=lambda x: x[1]
)

# Calculate the product
product = math.prod(number for number, count in result)

print("Top three:", result)
print("Product:", product)