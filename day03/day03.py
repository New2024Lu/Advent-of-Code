from pathlib import Path

# Read input
input_path = Path(__file__).with_name("input.txt")
text = input_path.read_text(encoding="utf-8")

matrix = text.splitlines()

rows = len(matrix)
cols = len(matrix[0])

count = 0

for x in range(rows):
    for y in range(cols):
        if matrix[x][y] == "#":

            for a in range(1, min(rows - x, cols - y)):
                if (matrix[x][y + a] == "#" and
                    matrix[x + a][y] == "#" and
                    matrix[x + a][y + a] == "#"):

                    count += 1

print(count)
