from pathlib import Path
import itertools

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


grid = [[ch for ch in line] for line in data.splitlines()]


def in_grid(i, j):
    return 0 <= i < len(grid) and 0 <= j < len(grid[i])


def neighbors(i, j):
    for di, dj in itertools.product([1, 0, -1], repeat=2):
        if di == 0 and dj == 0:
            continue
        ii, jj = i + di, j + dj
        if not in_grid(ii, jj):
            continue
        yield ii, jj


res = 0
first_iteration = True
while True:
    buffer = []
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == '@':
                counter = 0
                for ii, jj in neighbors(i, j):
                    if grid[ii][jj] == '@':
                        counter += 1
                if counter < 4:
                    buffer.append((i ,j))

    if not buffer:
        break

    while buffer:
        (i, j) = buffer.pop()
        grid[i][j] = '.'
        res += 1

    if first_iteration == True:
        print("Part 1:", res)
        first_iteration = False

print("Part 2:", res)
