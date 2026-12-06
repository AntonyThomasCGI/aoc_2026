from dataclasses import dataclass
from collections import defaultdict


"""dict of required length to list of indices"""
type PossibleIndices = dict[int, int]


@dataclass
class BarcodeTarget:
    """BarcodeTarget stores `possible_indices` for a particular `color` at `idx`."""
    color: str
    idx: int
    possible_indices: PossibleIndices


def get_barcode_target(color: str, target_idx: int) -> BarcodeTarget:
    # There will be one possible index per possible length (l) from 1 -> `target_idx`.
    # If l is a factor of `target_idx`, index and length will be equal, otherwise
    # index is `target_idx` % l
    possible_indices = {
        l: idx for l in range(1, target_idx + 1)
        if (idx := l if target_idx % l == 0 else target_idx % l)
    }
    return BarcodeTarget(
        color=color, idx=target_idx, possible_indices=possible_indices
    )


def solve():
    barcode = open("input.txt").read().replace("\n", "")
    targets = [
        get_barcode_target(color, i)
        for i, color in enumerate(barcode.strip("\n"), start=1)
        if color != "?"
    ]

    # Find the minimum length which contains a unique index for each target at that length
    min_length = len({bt.color for bt in targets})
    while True:
        used_indices = set()
        used_by_color = defaultdict(set)
        for target in targets:
            used = used_indices - used_by_color[target.color]
            i = target.idx if target.idx < min_length else min_length
            candidate = target.possible_indices[i]
            if candidate in used:
                min_length += 1
                break

            used_by_color[target.color].add(candidate)
            used_indices.add(candidate)
        else:
            break

    print(f"part 2: {min_length}")


if __name__ == "__main__":
    raise SystemExit(solve())

