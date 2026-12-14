from pathlib import Path
import math

input_path = Path(__file__).with_name("input.txt")
text = input_path.read_text(encoding="utf-8")

def all_numbers(data):
    numbers = set()        # 用 set 来保证集合里没有重复的数字
    for text in data.splitlines():
        left, right = text.split("-")
        numbers.add(int(left))
        for num in right.split(","):
            numbers.add(int(num))
    return numbers

def adjacency_list(data):
    adjacency = {}
    for line in data.splitlines():
        left, right = line.split("-")    # 将字符串 - 的左右分开
        left = int(left)                 # 将字符串 - 左边的字符串变成int
        if left not in adjacency:
            adjacency[left] = []        # 在字典中创建一个键为 left、值为空list的键值对
        for num in right.split(","):
            num = int(num)
            if num not in adjacency:
                adjacency[num] = []       # 在字典中创建一个键为 num、值为空list的键值对
            adjacency[left].append(num)
            adjacency[num].append(left)
    return adjacency

print(adjacency_list(text))

def vertex_number(data: dict):
    for key in data:
        if len(data[key]) == 2:
            return key
  
vertex_a = vertex_number(adjacency_list(text))
maxnum = max(all_numbers(text))
print(maxnum)

def find_center(adj):
    # ---------- 确定网格大小, 初始化空矩阵 ----------
    size = int(math.ceil((math.sqrt(maxnum))))   # 正方形边长
    grid = [[None] * size for _ in range(size)]

    # ---------- 用 vertex_a 作为 (0,0) ----------
    # 它的两个邻居分别放在 (0,1) 和 (1,0)
    # 注意：哪条边是“向右”哪条是“向下”是任意的，但必须保持一致性
    nbrs = adj[vertex_a]
    assert len(nbrs) == 2
    right, down = nbrs[0], nbrs[1]
    grid[0][0] = vertex_a
    grid[0][1] = right
    grid[1][0] = down
    checked = {vertex_a, right, down}   # 记录“当前已填的对角线”的端点，用于下一步

    # ---------- 逐层填充 ----------
    for k in range(2, size):
        # --- 填内部点 (i, k-i)，i = 1..k-1 ---
        for i in range(1, k):
            up = grid[i-1][k-i]      
            left = grid[i][k-i-1]   
            common = set(adj[up]) & set(adj[left])    # 共同未访问邻居
            candidates = [x for x in list(common) if x not in checked]
            if len(candidates) != 1:
                raise ValueError(f"Expected one candidate, got {candidates}")
            grid[i][k-i] = candidates[0]
            checked.add(candidates[0])
        
        # --- 填 (0,k)：它是 (0,k-1) 的邻居中未访问的那个 ---
        left = grid[0][k-1]
        candidates = [x for x in adj[left] if x not in checked] 
        if len(candidates) != 1:
            raise ValueError(f"Expected one candidate, got {candidates}")
        grid[0][k] = candidates[0]
        checked.add(candidates[0])

        # --- 填 (k,0)：同理，从 (k-1,0) 出发 ---
        up = grid[k-1][0]
        candidates = [x for x in adj[up] if x not in checked]
        grid[k][0] = candidates[0]
        checked.add(candidates[0])

    # ---------- 返回中心 ----------
    mid = size // 2
    return grid[mid][mid]

print(find_center(adjacency_list(text)))
