import itertools
from collections import defaultdict


with open('input.txt', 'r') as f:
    data = f.read()

tiles = [tuple(map(int, line.split(','))) for line in data.splitlines()]


def area(t1, t2):
    di = abs(t1[0] - t2[0]) + 1
    dj = abs(t1[1] - t2[1]) + 1
    return di * dj

areas = [(t1, t2, area(t1, t2)) for t1, t2 in itertools.combinations(tiles, 2)]
areas.sort(key=lambda x: -x[2])


polygon = {}
columns = defaultdict(list)

for (i, j), (i2, j2) in zip(tiles, tiles[1:] + [tiles[0]]):
    di = i2 - i
    dj = j2 - j

    d = abs(di + dj)

    polygon[i,j] = '@'
    columns[j].append((i,j))
    for _ in range(d - 1):
        i, j = i + di//d, j + dj//d
        if di == 0:
            polygon[i,j] = 'H'
            columns[j].append((i,j))
        else:
            polygon[i,j] = 'V'


for k in columns:
    columns[k].sort()


def perimeter_samples(t1, t2):
    i1, j1 = t1
    i2, j2 = t2

    step_i = 0 if i1 == i2 else 1 if i2 > i1 else -1
    step_j = 0 if j1 == j2 else 1 if j2 > j1 else -1

    di = abs(i2 - i1)
    dj = abs(j2 - j1)

    # Yield sparse samples first and then yield more and more dense samples
    for step_size in (5000,1000,1):
        for n in range(0, di + 1, step_size):
            yield i1 + n * step_i, j1
            yield i1 + n * step_i, j2

        for n in range(0, dj + 1, step_size):
            yield i1, j1 + n * step_j
            yield i2, j1 + n * step_j


def inside(i,j):
    if (i,j) in polygon:
        return True

    crossings = 0
    for (ii, jj) in columns[j]:
        if ii >= i:
            break
        elif polygon[ii,jj] == 'H':
            crossings += 1
        elif polygon[ii,jj] == '@' and (ii,jj+1) in polygon:
            assert polygon[ii,jj+1] == 'H' # Otherwise there are edge cases where this code does not work
            crossings += 1
        else:
            pass
    
    return crossings % 2 == 1


part2 = 0
for t1, t2, a in areas:
    for (i, j) in perimeter_samples(t1, t2):
        if not inside(i, j):
            break
    else:
        part2 = a
        break


print("Part 1:", areas[0][2])
print("Part 2:", part2)


import time

print(time.process_time())
