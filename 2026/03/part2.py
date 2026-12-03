from itertools import count
from typing import Iterable
import fileinput


def solve(lines: Iterable[str]) -> int:
    trees = set()
    for y, line in enumerate(lines):
        for x, symbol in enumerate(line.rstrip("\n")):
            if symbol == "#":
                trees.add((x, y))
            else:
                assert symbol == "."

    squares = 0
    for x, y in trees:  # NW
        for x2, y2 in trees:  # NE
            if not (x2 > x and y2 >= y):
                continue
            dx = x2 - x
            dy = y2 - y
            # SE
            x3 = x2 - dy
            y3 = y2 + dx
            if (x3, y3) not in trees:
                continue
            # SW
            x4 = x3 - dx
            y4 = y3 - dy
            if (x4, y4) not in trees:
                continue
            squares += 1
    return squares


if __name__ == "__main__":
    print(solve(fileinput.input()))
