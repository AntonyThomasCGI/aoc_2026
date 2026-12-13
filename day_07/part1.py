import re
from functools import lru_cache


INSTRUCTION_CACHE: dict[str, "Instruction"] = {}


class Instruction:

    REGEX = None

    def __init__(self, subject: str, args: list[int], dependencies: list[str]):
        self.subject = subject
        self.args = args
        self.dependencies = dependencies

    @classmethod
    def match_input(cls, line: str):
        match_ = cls.REGEX.match(line)
        if not match_:
            return None

        group_d = match_.groupdict()
        subject = group_d["subject"]
        args = []
        dependencies = []
        for k, grp in group_d.items():
            if k.startswith("arg"):
                args.append(int(grp))
            elif k.startswith("dep"):
                dependencies.append(grp)

        return cls(subject, args, dependencies)

    def resolve(self, dependency: str) -> tuple[int, int]:
        instruction = INSTRUCTION_CACHE[dependency]
        pos = instruction.get_position()
        return pos

    @lru_cache
    def get_position(self) -> tuple[int, int]:
        return self._get_position()

    def _get_position(self) -> tuple[int, int]:
        raise NotImplementedError("implement me!")


class AtInstruction(Instruction):

    REGEX = re.compile(r"(?P<subject>[A-Z]+) is at (?P<arg1>\d+),(?P<arg2>\d+)")

    def _get_position(self) -> tuple[int, int]:
        return (self.args[0], self.args[1])


class FromInstruction(Instruction):

    REGEX = re.compile(
        r"(?P<subject>[A-Z]+) is (?P<arg1>[\+-]\d+),(?P<arg2>[\+-]\d+) from (?P<dep1>[A-Z]+)"
    )

    def _get_position(self):
        x, y = self.args[0], self.args[1]
        dx, dy = self.resolve(self.dependencies[0])

        return (dx + x, dy + y)


class BetweenInstruction(Instruction):

    REGEX = re.compile(r"(?P<subject>[A-Z]+) is between (?P<dep1>[A-Z]+) and (?P<dep2>[A-Z]+)")

    def _get_position(self):
        ax, ay = self.resolve(self.dependencies[0])
        bx, by = self.resolve(self.dependencies[1])

        return ((ax + bx) // 2, (ay + by) // 2)


def solve():
    instructions_classes = (AtInstruction, FromInstruction, BetweenInstruction)

    for line in open("input.txt"):
        line = line.strip("\n")
        for instruction_cls in instructions_classes:
            instruction = instruction_cls.match_input(line)
            if instruction is not None:
                INSTRUCTION_CACHE[instruction.subject] = instruction
                break

    x, y = INSTRUCTION_CACHE["SHOVEL"].get_position()
    print(f"part 1: {x},{y}")


if __name__ == "__main__":
    raise SystemExit(solve())
