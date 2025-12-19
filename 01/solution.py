from pathlib import Path
import numpy as np

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()

spins = []
for line in data.splitlines():
    if line[0] == 'L':
        spins.append(int(line[1:]))
    else:
        spins.append(-int(line[1:]))

wheel = np.arange(100)
wheel = np.roll(wheel, 50)

part1 = 0
part2 = 0
for n_steps in spins:

    complete_rolls = abs(n_steps) // 100

    remainder = abs(n_steps) % 100
    remainder = np.sign(n_steps) * remainder

    prev = wheel[0]
    wheel = np.roll(wheel, remainder)
    current = wheel[0]

    if current == 0:
        part1 += 1

    part2 += complete_rolls
    if (prev - remainder >= 100) or (prev > 0 and prev - remainder <= 0):
        part2 += 1

print("Part 1:", part1)
print("Part 2:", part2)
