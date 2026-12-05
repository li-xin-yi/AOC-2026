import sys
pattern = "roygbv"
idx = {c: i for i, c in enumerate(pattern)}

def read_input(file_path):
    with open(file_path, 'r') as f:
        return f.read().strip()

def dist(a, b):
    if idx[a] < idx[b]:
        return idx[b] - idx[a]
    else:
        return len(pattern) - idx[a] + idx[b]

instructions = read_input('inputs/day02.txt')

last = 'r'
res = 0
for p in instructions:
    res += dist(last, p)
    last = p


print(f"Part 1: {res}")
