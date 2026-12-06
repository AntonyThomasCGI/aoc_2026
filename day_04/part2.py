from dataclasses import dataclass
from collections import defaultdict


@dataclass(slots=True, frozen=True)
class BarcodeTarget:
    color: str
    idx: int


def solve():
    barcode = open("input.txt").read().replace("\n", "")
    targets = [
        BarcodeTarget(color, i)
        for i, color in enumerate(barcode.strip("\n"), start=1)
        if color != "?"
    ]

    # Find the minimum length which contains a unique index for each target at that length
    length = len({bt.color for bt in targets})
    while True:
        used_indices = set()
        used_by_color = defaultdict(set)
        for target in targets:
            used = used_indices - used_by_color[target.color]
            # There is one possible idx location for each given `length`, calculate
            idx = target.idx if target.idx < length else (
                length if target.idx % length == 0 else target.idx % length
            )
            if idx in used:
                length += 1
                break

            used_by_color[target.color].add(idx)
            used_indices.add(idx)
        else:
            break

    print(f"part 2: {length}")


if __name__ == "__main__":
    raise SystemExit(solve())
