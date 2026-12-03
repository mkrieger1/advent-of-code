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
    max_x = max(x for x, _ in trees)
    max_y = max(y for _, y in trees)

    squares = 0
    for left, top in trees:
        if left == max_x or top == max_y:
            continue
        assert left < max_x
        assert top < max_y
        max_size = min(max_x - left, max_y - top) + 1
        for size in range(1, max_size):
            if (
                (left + size, top) in trees
                and (left, top + size) in trees
                and (left + size, top + size) in trees
            ):
                squares += 1
    return squares


if __name__ == "__main__":
    print(solve(fileinput.input()))
