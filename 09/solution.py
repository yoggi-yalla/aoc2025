from pathlib import Path
import itertools


with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()

tiles = [tuple(map(int, line.split(','))) for line in data.splitlines()]

polygon = {}
horizontal_lines = [] # (row, j_start, j_end)

for (i, j), (i2, j2) in zip(tiles, tiles[1:] + [tiles[0]]):
    di = i2 - i
    dj = j2 - j

    if di == 0:
        horizontal_lines.append((i, min(j, j2), max(j, j2)))

    d = abs(di + dj)

    polygon[i,j] = '@'
    for _ in range(d - 1):
        i, j = i + di//d, j + dj//d
        if di == 0:
            polygon[i,j] = 'H'
        else:
            polygon[i,j] = 'V'

horizontal_lines.sort()


# Yield samples from the perimeter of the rectangle spanned by two tiles t1 and t2
def perimeter_samples(t1, t2):
    i1, j1 = t1
    i2, j2 = t2

    step_i = 0 if i1 == i2 else 1 if i2 > i1 else -1
    step_j = 0 if j1 == j2 else 1 if j2 > j1 else -1

    di = abs(i2 - i1)
    dj = abs(j2 - j1)

    # Yield opposing corners
    yield i1, j2
    yield i2, j1

    # Yield sparse samples first, then dense samples
    for step_size in (1000, 1):
        for n in range(0, di + 1, step_size):
            yield i1 + n * step_i, j1
            yield i1 + n * step_i, j2

        for n in range(0, dj + 1, step_size):
            yield i1, j1 + n * step_j
            yield i2, j1 + n * step_j


# Check if a given tile is inside the polygon
def inside(tile):
    if tile in polygon:
        return True

    i, j = tile
    crossings = 0
    for ii, j_start, j_end in horizontal_lines:
        if ii >= i:
            break
        else:
            crossings += 1 if j_start < j <= j_end else 0
    
    return crossings % 2 == 1


def area(t1, t2):
    di = abs(t1[0] - t2[0]) + 1
    dj = abs(t1[1] - t2[1]) + 1
    return di * dj


areas = [(t1, t2, area(t1, t2)) for t1, t2 in itertools.combinations(tiles, 2)]
areas.sort(key=lambda x: -x[2])

print("Part 1:", areas[0][2])


part2 = 0
for t1, t2, a in areas:
    for tile in perimeter_samples(t1, t2):
        if not inside(tile):
            break
    else:
        part2 = a
        break

print("Part 2:", part2)
