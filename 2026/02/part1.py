import fileinput


sequence = "roygbv"


def solve(program: str) -> int:
    """
    >>> solve("roygbv")
    11
    >>> solve("vbgyor")
    30
    >>> solve("vvvvvv")
    35
    """

    position = "r"
    total = 0
    for c in program:
        current_location = sequence.index(position)
        next_location = sequence.index(c)
        distance = (next_location - current_location - 1) % len(sequence) + 1
        total += distance
        position = c
    return total


if __name__ == "__main__":
    for line in fileinput.input():
        print(solve(line.strip()))
