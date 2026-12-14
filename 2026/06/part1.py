import fileinput
import logging
from collections import Counter
from itertools import count
from typing import Iterable

logging.basicConfig(level="DEBUG")


type Id = str
type Connections = dict[Id, set[Id]]


def add_connections(line: str, connections: Connections) -> None:
    first, others = line.strip().split("-")
    seconds = others.split(",")

    for second in seconds:
        connections.setdefault(first, set()).add(second)
        connections.setdefault(second, set()).add(first)


def find_border(corner: Id, connections: Connections) -> list[Id]:
    """Walk along an arbitrary of the two borders until finding the next corner."""

    # First step:
    # x--3--
    # |  |
    # 3--
    # |
    #
    # Next steps:
    # --s--x--3--
    #      |  |
    #    --4--
    #      |
    #
    # Last step:
    # --s--x--2
    #      |  |
    #    --4--
    #      |
    #
    # x = current
    # s = already seen
    # 2/3/4 = candidates (number of connections)

    seen = [corner]
    current_light = corner
    for i in count(len(seen) + 1):
        current_light = next(
            light for light in connections[current_light]
            if light not in seen and len(connections[light]) <= 3
        )
        seen.append(current_light)
        if len(connections[current_light]) == 2:
            break
    assert i == len(seen)
    return seen


def find_middle(border: list[Id], connections: Connections) -> Id:
    """
    Find the middle of the grid by starting in the midpoint of a border and
    walking orthogonally.
    """

    # Step 0: Mark the 3 centermost lights of the border as already seen:
    # c--...--s--s--s--...--c
    # 1                     N
    #
    # Step 1: Go from the middle position to the next light not already seen:
    #         s--x--s
    #            |
    #            o
    #
    # Step 2/3: Mark the lights that are both connected to the side positions
    # and to the next middle position (but not the original middle) as seen:
    #       --s--x--s--
    #         |  |  |
    #         o--o--o
    #
    # Repeat until reaching row N // 2 (counting from 0):
    #         s--s--s
    #         |  |  |
    #         s--x--s
    #            |
    #            o

    N = len(border)
    m = N // 2

    left = border[m - 1]
    middle = border[m]
    right = border[m + 1]
    seen = {left, middle, right}

    for row in range(1, m + 1):
        new_middle = next(light for light in connections[middle] if light not in seen)
        if row == m:
            return new_middle
        left = next(
            light for light in connections[left]
            if light != middle and new_middle in connections[light]
        )
        right = next(
            light for light in connections[right]
            if light != middle and new_middle in connections[light]
        )
        middle = new_middle
        seen |= {left, middle, right}

    assert False, "unreachable"


def solve(lines: Iterable[str]) -> Id:
    connections: Connections = {}
    for line in lines:
        add_connections(line, connections)

    # Observation for my given puzzle input:
    # For a grid of size N, all N² lights exist and are all connected to each
    # other, but the IDs may use higher numbers than N, i.e. some numbers
    # between 1 and N are not used.
    # (Plot twist: all numbers from 1 to N-1 are used, only N is replaced by
    # a higher number.)
    logging.debug(
        "Lights: %s, min. ID: %s, max. ID: %s",
        len(connections),
        min(int(x) for x in connections),
        max(int(x) for x in connections),
    )
    # There should be:
    # - 4 lights with 2 connections (the corners)
    # - 4 * (N - 2) lights with 3 connections (the borders)
    # - (N - 2)² lights with 4 connections (the interior)
    counts = Counter(len(c) for c in connections.values())
    logging.debug("Connection counts: %s", counts)

    corners = [i for i, c in connections.items() if len(c) == 2]
    assert len(corners) == 4, "expected exactly 4 lights with exactly 2 connections"

    # Find one of the borders, and thereby N, starting from an arbitrary corner.
    border = find_border(corners[0], connections)
    logging.debug("Size: %s", N := len(border))
    assert N % 2 == 1, "expected odd grid size"
    assert counts[3] == 4 * (N - 2)
    assert counts[4] == (N - 2) ** 2

    return find_middle(border, connections)


if __name__ == "__main__":
    print(solve(fileinput.input()))
