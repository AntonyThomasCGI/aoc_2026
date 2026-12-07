from itertools import groupby
from collections import defaultdict


class LightTracker(defaultdict):
    """A defaultdict(set) implementation which tracks light connections."""

    def __init__(self):
        super().__init__(set)

    def __bool__(self):
        """Return True if connections exist else False."""
        return any(self.values())

    def connect_lights(self, source_ids: list[str], target_ids: list[str]):
        """Connect source ID lights to target ID lights."""
        for source_id in source_ids:
            for target_id in target_ids:
                self[source_id].add(target_id)
                self[target_id].add(source_id)

    def disconnect_lights(self, source_ids: list[str], target_ids: list[str]):
        """Disconnect source ID lights from target ID lights."""
        for source_id in list(source_ids):
            for target_id in list(target_ids):
                self[target_id].remove(source_id)
                self[source_id].remove(target_id)
                if not self[source_id]:
                    del self[source_id]


def solve():
    lights = LightTracker()
    for line in open("input.txt"):
        src_ids, tgt_ids = (x.split(",") for x in line.strip("\n").split("-"))
        lights.connect_lights(src_ids, tgt_ids)

    while lights:
        s = sorted(lights.items(), key=lambda l: len(l[1]))
        _, borders = next(groupby(s, key=lambda l: len(l[1])))
        for src_id, tgt_ids in list(borders):
            lights.disconnect_lights([src_id], tgt_ids)

    print(f"part 1: {next(iter(lights))}")


if __name__ == "__main__":
    raise SystemExit(solve())
