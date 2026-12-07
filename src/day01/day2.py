import sys
from collections import Counter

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
res1 = 0
for p in instructions:
    res1 += dist(last, p)
    last = p

cnt = Counter(instructions)
res2 = 0
last = 'r'

while cnt:
    next_color = max(cnt.keys(), key=lambda c: dist(last, c))
    res2 += dist(last, next_color)
    res2 += len(pattern) * (cnt[next_color] - 1)
    last = next_color
    del cnt[next_color]

print(f"Part 1: {res1}")
print(f"Part 2: {res2}")
