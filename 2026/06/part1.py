import logging
import fileinput
from collections import Counter
from math import ceil, sqrt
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


def solve(lines: Iterable[str]) -> int:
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
    logging.debug("Connections: %s", Counter(len(c) for c in connections.values()))

    corners = [i for i, c in connections.items() if len(c) == 2]
    assert len(corners) == 4, "expected exactly 4 lights with exactly 2 connections"
    return 0


if __name__ == "__main__":
    print(solve(fileinput.input()))
