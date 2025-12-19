from pathlib import Path
from functools import cache
from itertools import chain, combinations

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()

data = data.replace('.', '0').replace('#', '1')


indicators = []
buttons = []
joltages = []

for line in data.splitlines():
    i, *b, j = line.split(' ')
    
    indicators.append(tuple(int(x) for x in i[1:-1]))
    buttons.append(tuple(tuple(int(x) for x in button[1:-1].split(',')) for button in b))
    joltages.append(tuple(int(x) for x in j[1:-1].split(',')))


@cache
def powerset(iterable):
    s = list(iterable)
    return tuple(chain.from_iterable(combinations(s, r) for r in range(len(s)+1)))

@cache
def possible_patterns_to_parity(parity, buttons):
    out = []
    patterns = powerset(buttons)
    for pattern in patterns:
        pattern_parity = [0]*len(parity)
        for button in pattern:
            for idx in button:
                pattern_parity[idx] += 1
        pattern_parity = tuple(t%2 for t in pattern_parity)
        if pattern_parity == parity:
            out.append(pattern)
    return out

@cache
def n_presses_to_goal(goal, buttons):
    if all(x == 0 for x in goal):
        return 0

    parity = tuple(x % 2 for x in goal)

    best = 1_000_000
    for pattern in possible_patterns_to_parity(parity, buttons):
        new_goal = list(goal)
        for button in pattern:
            for idx in button:
                new_goal[idx] -= 1

        new_goal = tuple(x // 2 for x in new_goal)
        
        if any(x < 0 for x in new_goal):
            continue

        best = min(best, len(pattern) + 2 * n_presses_to_goal(new_goal, buttons))

    return best


part1 = 0
part2 = 0
for i, b, j in zip(indicators, buttons, joltages):

    patterns = possible_patterns_to_parity(i, b)
    part1 += min(len(p) for p in patterns)

    part2 += n_presses_to_goal(j, b)


print("Part 1:", part1)
print("Part 2:", part2)

import time
print(time.process_time()) # 22s
