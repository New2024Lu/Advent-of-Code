from pathlib import Path
path = "roygbv"
input_path = Path(__file__).with_name("input.txt")
text = input_path.read_text(encoding="utf-8")
positions = [path.index(x) for x in text]
priority = "rvbgyo"
total = 0
current = 0
rearranged = sorted(text, key=lambda x: priority.index(x))
'''
for position in positions:
    distance = (position - current) % 6

    if distance == 0:
        distance = 6

    total += distance
    current = position

print(total)
'''
for letter in rearranged:
    position = path.index(letter)

    distance = (position - current) % 6

    if distance == 0:
        distance = 6

    total += distance
    current = position

print("".join(rearranged))
print(total)