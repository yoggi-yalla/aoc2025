from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


def parse(pair):
    a, b = pair.split('-')
    return (int(a), int(b))

id_ranges = [parse(pair) for pair in data.split(',')]


part1 = 0
part2 = 0
for id_from, id_to in id_ranges:
    for id in range(id_from, id_to + 1):
        id_string = str(id)
        id_len = len(id_string)

        for n_repeats in range(2, id_len + 1):
            if id_len % n_repeats == 0:
                substring = id_string[:id_len//n_repeats]
                if id_string == substring * n_repeats:
                    part2 += id

                    if n_repeats == 2:
                        part1 += id

                    break

print("Part 1:", part1)
print("Part 2:", part2)
