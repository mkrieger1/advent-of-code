import fileinput

from part1 import sequence, solve as solve1


def optimize(program) -> str:
    """
    >>> optimize("rybryb")
    'rrbbyy'
    >>> optimize("vrvbvg")
    'rvvvbg'
    """
    mod_sequence = sequence[1:] + sequence[:1]
    return "".join(sorted(program, key=lambda c: mod_sequence.index(c), reverse=True))


def solve(program: str) -> int:
    """
    >>> solve("rybryb")
    32
    >>> solve("vrvbvg")
    33
    >>> solve("groovyyoyo")
    55
    >>> solve("roygbvroygbvroygbv")
    103
    """
    return solve1(optimize(program))


if __name__ == "__main__":
    for line in fileinput.input():
        print(solve(line.strip()))
