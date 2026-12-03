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
    min_x = min(t[0] for t in trees)
    max_x = max(t[0] for t in trees)
    min_y = min(t[1] for t in trees)
    max_y = max(t[1] for t in trees)

    squares = 0
    for x, y in trees:
        for size in count(1):
            if y + size > max_y:
                break
            for shift in range(size):
                nw = x, y
                ne = x + size - shift, y + shift
                se = x + size - 2 * shift, y + size
                sw = x - shift, y + size - shift
                corners = (nw, ne, se, sw)
                top = nw[1]
                right = ne[0]
                bottom = se[1]
                left = sw[0]
                assert min(c[0] for c in corners) == left
                assert max(c[0] for c in corners) == right
                assert min(c[1] for c in corners) == top
                assert max(c[1] for c in corners) == bottom
                assert top >= min_y
                if right > max_x:
                    continue
                assert bottom <= max_y
                if left < min_x:
                    break
                if all(c in trees for c in corners):
                    squares += 1
    return squares


if __name__ == "__main__":
    print(solve(fileinput.input()))
