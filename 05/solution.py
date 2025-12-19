from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()

g1, g2 = data.split('\n\n')

ranges = []
for line in g1.splitlines():
    left, right = line.split('-')
    ranges.append((int(left), int(right)))

ingredients = [int(line) for line in g2.splitlines()]

part1 = 0
for i in ingredients:
    for left, right in ranges:
        if left <= i <= right:
            part1 += 1
            break


def overlapping(range1, range2):
    l1, r1 = range1
    l2, r2 = range2
    return l2 <= l1 <=r2 or l1 <= l2 <= r1

def union(range1, range2):
    l1, r1 = range1
    l2, r2 = range2
    return min(l1, l2), max(r1, r2)


# Remove any overlapping range
while 1:
    b = False
    ranges.sort()
    for i, r1 in enumerate(ranges):
        for ii, r2 in enumerate(ranges):
            if r1 is r2:
                continue
            if overlapping(r1, r2):
                rr = union(r1, r2)
                ranges.pop(ii)
                ranges.pop(i)
                ranges.append(rr)
                b = True
                break
        if b:
            break
    if not b:
        break


part2 = 0
for l, r in ranges:
    part2 += r - l + 1


print("Part 1:", part1) # 694
print("Part 2:", part2) # 352716206375547
