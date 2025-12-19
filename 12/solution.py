from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


def active_pixels(piece):
    return sum(p == '#' for line in piece for p in line)


groups = data.split('\n\n')

pieces = []
for g in groups[:-1]:
    pieces.append([[c for c in line] for line in g.splitlines()[1:]])


piece_sizes = [active_pixels(p) for p in pieces]

areas = []
specs = []
for line in groups[-1].splitlines():
    g1, g2 = line.split(': ')
    b, h = g1.split('x')

    areas.append((int(b), int(h)))
    specs.append(tuple(int(x) for x in g2.split()))


unknown = 0
definitely_possible = 0
definitely_impossible = 0
for (b, h), spec in zip(areas, specs):
    full_area = b * h

    b_trim = b - b % 3
    h_trim = h - h % 3
    trimmed_area = b_trim * h_trim
    
    # Minimum area required by the spec
    min_requirement = sum(n*piece_sizes[i] for i, n in enumerate(spec))

    # Maximum area required by the spec
    max_requirement = sum(n * 9 for n in spec)


    if full_area < min_requirement:
        # Not enough room to fit all pieces
        definitely_impossible += 1

    elif trimmed_area >= max_requirement:
        # We can fit all pieces without interleaving them at all
        definitely_possible += 1
    
    else:
        # Requires further investigation
        unknown += 1


assert unknown == 0

print("Part 1 & 2:", definitely_possible)
