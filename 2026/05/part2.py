import fileinput
from collections import deque
from copy import deepcopy
from itertools import product

from part1 import Number, parse_buttons


def solve(line: str) -> int:
    available_buttons = parse_buttons(line)
    reachable_numbers = {0}

    new_numbers = deque([Number()])
    while new_numbers:
        start = new_numbers.popleft()
        for button in available_buttons:
            n = deepcopy(start)
            n.press(button)
            v = n.value
            if len(str(v)) > 4 or v in reachable_numbers:
                continue
            new_numbers.append(n)
            reachable_numbers.add(v)

    return sum(reachable_numbers)


if __name__ == "__main__":
    line = fileinput.input().readline()
    print(solve(line))
