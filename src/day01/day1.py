from collections import Counter

def read_input(file_path):
    with open(file_path, 'r') as f:
        return [int(line.strip()) for line in f.readlines()]

def solve_part1(input_data):
    cnt = Counter(input_data)
    a, b, c = [x[0] for x in cnt.most_common(3)]

    return a * b * c

def solve_part2(input_data):
    cnt = Counter(input_data)
    a, b, c = [x[0] for x in cnt.most_common()[-3:]]

    return a * b * c



input_data = read_input('inputs/day01.txt')
result_part1 = solve_part1(input_data)
result_part2 = solve_part2(input_data)
print(f"Part 1: {result_part1}")
print(f"Part 2: {result_part2}")