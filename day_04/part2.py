from collections import defaultdict


def solve():
    barcode_it = enumerate(open("input.txt").read().replace("\n", ""), start=1)
    targets = [(color, i) for i, color in barcode_it if color != "?"]

    # Find the minimum length which contains a unique index for each target at that length
    length = 1
    while True:
        used_indices = set()
        used_by_color = defaultdict(set)
        for color, i in targets:
            used = used_indices - used_by_color[color]
            # There is one possible idx location for each given `length`, calculate
            idx = i if i < length else (length if i % length == 0 else i % length)
            if idx in used:
                length += 1
                break

            used_by_color[color].add(idx)
            used_indices.add(idx)
        else:
            break

    print(f"part 2: {length}")


if __name__ == "__main__":
    raise SystemExit(solve())
