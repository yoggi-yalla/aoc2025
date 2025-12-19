from pathlib import Path

with open(Path(__file__).parent / "input.txt") as f:
    data = f.read()


banks = [[int(ch) for ch in line] for line in data.splitlines()]


def output_joltage(banks, n_batteries):
    ret = 0
    for bank in banks:
        best_joltages = [0] * n_batteries

        i = 0
        while i < len(bank) - 1:
            current_joltage = bank[i]

            for ii, best_joltage in enumerate(best_joltages):
                if current_joltage > best_joltage and i <= len(bank) - len(best_joltages) + ii:
                    best_joltages[ii] = current_joltage
                    for iii in range(ii + 1, len(best_joltages)):
                        best_joltages[iii] = 0
                    break

            i += 1

        ret += int(''.join([str(s) for s in best_joltages]))

    return ret


print("Part 1:", output_joltage(banks, 2))
print("Part 2:", output_joltage(banks, 12))
