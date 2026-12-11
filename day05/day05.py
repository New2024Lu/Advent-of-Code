from pathlib import Path
import re
from itertools import product   # product 

input_path = Path(__file__).with_name("input.txt")
text = input_path.read_text(encoding="utf-8")
buttons = re.findall(r'\[(.*?)\]', text)

def apply(b: str, n: int) -> int:         # 自定义一个函数apply，执行一个按键的计算
    if b.isdigit():                       # "9"  拼接数字
        return int(str(n) + b)
    elif b.startswith('*'):               # "*9" 乘法
        return n * int(b[1:])
    elif b.startswith('/'):               # "/2" 整除
        return n // int(b[1:])
    elif '->' in b:                       # "1->9" 替换所有 1
        A, B = b.split('->')
        return int(str(n).replace(A, B))
    elif b == 'oct':                      # 转八进制字符串（比如：'0o173'），去掉前缀的两个字母，再当十进制读
        return int(oct(n)[2:])
    elif b == 'bksp':                     # 删最右一位，0 仍为 0
        t = str(n)[:-1]
        return int(t) if t else 0
    else:
        raise ValueError(f"未知命令: {b}")
    
# 执行命令；结果超过 max_digits 位则命令不生效，返回原值
def atMostFourDigits(b: str, n: int, max_digits: int = 4) -> int:
    new = apply(b, n)
    if len(str(new)) > max_digits:
        return n
    return new

# 处理一串命令
def run_sequence(seq, start=0): 
    n = start
    for b in seq:
        n = atMostFourDigits(b, n)
    return n

# 所有长度 1~3 的有序排列，允许重复使用按钮
'''
results = set()
for length in (1, 2, 3):
    for seq in product(buttons, repeat=length):  # 用 product 将buttons里的命令有序排列组合
        results.add(run_sequence(seq))
'''

# 无限次版本：BFS 按数值去重
def all_reachable(start=0, max_digits=4, safety=100):
    """
    从 start 出发，任意长度命令序列能到达的所有不同数值。
    按数值去重 BFS, 新数值不再产生就停。
    """
    reachable = set()
    frontier = {start}

    for step in range(1, safety + 1):
        new_frontier = set()
        for n in frontier:
            for b in buttons:
                m = atMostFourDigits(b, n, max_digits)
                if m not in reachable:
                    reachable.add(m)
                    new_frontier.add(m)
        if not new_frontier:
            break
        frontier = new_frontier

    return reachable

results = all_reachable(start=0)
# print("不同结果数量:", len(results))
# print("结果:", sorted(results))
print("总和:", sum(results))

