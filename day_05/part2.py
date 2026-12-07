import re
from functools import partial

MICROWAVE = [
    (r"(\d+)", lambda a, d: d * 10 + a if d else a),
    (r"\*(\d+)", lambda a, d: d * a),
    (r"/(\d+)", lambda a, d: d // a),
    (r"(\d+)->(\d+)", lambda a, b, d: int(str(d).replace(str(a), str(b)))),
    (r"oct", lambda d: int(f"{d:o}")),
    (r"bksp", lambda d: d // 10),
]
REG_TO_FUNC = [(re.compile(r"\[" + pattern + r"\]"), func) for pattern, func in MICROWAVE]


def solve():
    buttons = []
    for token in next(open("input.txt")).split(" "):
        for reg, func in REG_TO_FUNC:
            match_ = reg.match(token)
            if match_:
                args = [int(x) for x in match_.groups()]
                buttons.append(partial(func, *args))
                break

    numbers = set([0])
    for _ in range(len(buttons) ** 2):
        for number in list(numbers):
            for button in buttons:
                r = button(number)
                if r > 9999:
                    continue
                numbers.add(r)

    print(f"part 2: {sum(numbers)}")


if __name__ == "__main__":
    raise SystemExit(solve())
