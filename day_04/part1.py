from dataclasses import dataclass
from collections import defaultdict


@dataclass(slots=True, frozen=True)
class BarcodeTarget:
    color: str
    idx: int


def solve():
    running_total = 0
    for barcode in open("input.txt"):
        targets = [
            BarcodeTarget(color=color, idx=i)
            for i, color in enumerate(barcode.strip("\n"), start=1)
            if color != "?"
        ]
        if not targets:
            running_total += 1
            continue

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

        running_total += length

    print(f"part 1: {running_total}")


if __name__ == "__main__":
    raise SystemExit(solve())
