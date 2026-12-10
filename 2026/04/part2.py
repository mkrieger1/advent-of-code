from typing import Iterable
import fileinput

from part1 import min_instructions


def solve(lines: Iterable[str]) -> int:
    return min_instructions("".join(line.strip() for line in lines))


if __name__ == "__main__":
    print(solve(fileinput.input()))
