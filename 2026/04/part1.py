from typing import Iterable
import fileinput


def min_instructions(barcode: str) -> int:
    unique_letters = set(barcode) - set("?")
    if len(unique_letters) <= 1:
        return 1
    n = len(unique_letters)

    while True:
        instructions = list(barcode[:n])
        for start in range(n, len(barcode), n):
            end = start + n
            segment = barcode[start:end]
            if check_segment(instructions, segment):
                continue
            n = start + 1
            break
        else:
            break

    return n


def check_segment(instructions: list[str], segment: str) -> bool:
    for i, (a, b) in enumerate(zip(instructions, segment)):
        if a == b or b == "?":
            continue
        if a == "?":
            instructions[i] = b
            continue
        return False
    else:
        return True


def solve(lines: Iterable[str]) -> int:
    return sum(min_instructions(line.strip()) for line in lines)


if __name__ == "__main__":
    print(solve(fileinput.input()))
