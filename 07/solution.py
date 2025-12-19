from pathlib import Path
from collections import defaultdict

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()

grid = [[ch for ch in line] for line in data.splitlines()]


s_index = data.find('S')

paths_to_beam = defaultdict(int)
paths_to_beam[0,s_index] = 1

beams = set([s_index])


part1 = 0
for i in range(1, len(grid)):
    removals = []
    adds = []
    for j in beams:
        paths_to_beam[i,j] += paths_to_beam[i-1,j]
        if grid[i][j] == '^':
            paths_to_beam[i,j-1] += paths_to_beam[i,j]
            paths_to_beam[i,j+1] += paths_to_beam[i,j]
            removals.append(j)
            adds.append(j-1)
            adds.append(j+1)
            part1 += 1

    while removals:
        beams.remove(removals.pop())
    while adds:
        beams.add(adds.pop())

part2 = sum(v for k,v in paths_to_beam.items() if k[0] == len(grid)-1)


print("Part 1:", part1)
print("Part 2:", part2)
