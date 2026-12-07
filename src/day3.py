def read_input(file_path):
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

grid = read_input('inputs/day3.txt')


def solve_part1(grid):
    n, m = len(grid), len(grid[0])
    res = 0
    for x1 in range(n):
        for y1 in range(m):
            if grid[x1][y1] == '.':
                continue
            for d in range(1, min(n-x1, m-y1)):
                x2, y2 = x1 + d, y1 + d
                if grid[x2][y2] == '#' and grid[x1][y2] == '#' and grid[x2][y1] == '#':
                    res += 1
    return res


def solve_part2(grid):
    n, m = len(grid), len(grid[0])
    res = 0
    for x1 in range(n):
        for y1 in range(m):
            if grid[x1][y1] == '.':
                continue
            for d1 in range(1, n - x1):
                for d2 in range(1, m - y1):
                    if d2 == 0: continue
                    # rotate (d1, d2) 90 degrees clockwise to get (d2, -d1)
                    # rotate (d2, -d1) 90 degrees clockwise to get (-d1, -d2)
                    x2, y2 = x1 + d1, y1 + d2
                    x3, y3 = x2 + d2, y2 - d1
                    x4, y4 = x3 - d1, y3 - d2
                    if 0 <= x2 < n and 0 <= y2 < m and 0 <= x3 < n and 0 <= y3 < m and 0 <= x4 < n and 0 <= y4 < m:
                        if grid[x2][y2] == '#' and grid[x3][y3] == '#' and grid[x4][y4] == '#':
                            res += 1
    return res 

res1 = solve_part1(grid)
print(f"Part 1: {res1}")
print(f"Part 2: {res1 + solve_part2(grid)}")