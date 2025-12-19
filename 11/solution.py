from pathlib import Path
from collections import defaultdict
from functools import cache

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


tree = defaultdict(list)

for line in data.splitlines():
    g1, g2 = line.split(': ')
    tree[g1].extend(g2.split())


@cache
def count_paths(f, t):
    if f == t:
        return 1
    return sum(count_paths(v, t) for v in tree[f])


print("Part 1:", count_paths('you', 'out'))


path1 = ['svr', 'fft', 'dac', 'out']
path2 = ['svr', 'dac', 'fft', 'out']

for path in (path1, path2):
    part2 = 1
    for f, t in zip(path, path[1:]):

        part2 *= count_paths(f, t)
    if part2 != 0:
        print("Part 2:", part2)
