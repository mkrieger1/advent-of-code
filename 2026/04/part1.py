from typing import Iterable
import fileinput


def min_instructions(barcode: str) -> int:
    for length in range(1, len(barcode) + 1):
        for start in range(length):
            letters = set(barcode[start::length]) - set("?")
            if len(letters) > 1:
                break
        else:
            return length
    assert False, "unreachable"


def solve(lines: Iterable[str]) -> int:
    return sum(min_instructions(line.strip()) for line in lines)


if __name__ == "__main__":
    print(solve(fileinput.input()))
