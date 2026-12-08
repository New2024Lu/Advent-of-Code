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

            for n in range(1, rows):
                for m in range(1, cols):

                    # A
                    ax = x + n
                    ay = y + m

                    # B
                    bx = x + m
                    by = y - n

                    # C
                    cx = x + n + m
                    cy = y + m - n

                    # 检查四个点是否在矩阵内
                    if (0 <= ax < rows and 0 <= ay < cols and
                        0 <= bx < rows and 0 <= by < cols and
                        0 <= cx < rows and 0 <= cy < cols):

                        if (matrix[ax][ay] == "#" and
                            matrix[bx][by] == "#" and
                            matrix[cx][cy] == "#"):

                            count += 1

print(count)
