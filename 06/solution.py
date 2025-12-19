from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


grid = [[x for x in line.split()] for line in data.splitlines()]

expr = [col[-1].join(col[:-1]) for col in zip(*grid)]


part1 = 0
for e in expr:
    part1 += eval(e)

print("Part 1:", part1)


chargrid = [[ch for ch in line] for line in data.splitlines()]

part2 = 0
buffer = []
for col in zip(*chargrid):
    if col[-1] != ' ':
        operator = col[-1]
    num = ''.join(col[:-1]).strip()
    if num == '':
        part2 += eval(operator.join(buffer))
        buffer = []
    else:
        buffer.append(num)

part2 += eval(operator.join(buffer))

print("Part 2:", part2)
