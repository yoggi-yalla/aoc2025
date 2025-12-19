from pathlib import Path
import itertools
import math

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


junctions = [tuple(int(x) for x in line.split(',')) for line in data.splitlines()]


distances = [(j1, j2, math.dist(j1,j2)) for j1, j2 in itertools.combinations(junctions,2)]
distances.sort(key=lambda x: x[2])

circuits = []

master = set()


for i, (j1, j2, dist) in enumerate(distances):
    master.add(j1)
    master.add(j2)

    for c in circuits:
        if j1 in c or j2 in c:
            c.add(j1)
            c.add(j2)
            break
    else:
        circuits.append(set([j1,j2]))
    
    # merge any overlapping circuits
    for c1, c2 in itertools.combinations(circuits, 2):
        if c1.intersection(c2):
            c1.update(c2)
            c2.clear()
            break

    # remove empty circuits
    circuits = [c for c in circuits if len(c) > 0]

    if i == 1000 - 1:
        circuits.sort(key=lambda x: -len(x))
        part1 = 1
        for c in circuits[:3]:
            part1 *= len(c)
        print("Part 1:", part1)

    if len(circuits) == 1 and len(master) == 1000:
        print("Part 2:", j1[0]*j2[0])
        break
