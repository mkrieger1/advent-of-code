from __future__ import annotations

import fileinput
import re
from typing import Iterable, Self


class NoMatch:
    pass


class At:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"At({self.x}, {self.y})"

    @classmethod
    def parse(cls: type[Self], line: str) -> tuple[Id, Self] | NoMatch:
        if not (m := re.match(r"(\w+) is at (\d+),(\d+)", line)):
            return NoMatch()
        name = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        return name, cls(x, y)

    def evaluate(self, locations: dict[Id, Location]) -> tuple[int, int]:
        return self.x, self.y

class From:
    def __init__(self, other: Id, x: int, y: int):
        self.other = other
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f"From({self.other}, {self.x}, {self.y})"

    @classmethod
    def parse(cls: type[Self], line: str) -> tuple[Id, Self] | NoMatch:
        if not (m := re.match(r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)", line)):
            return NoMatch()
        name = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        other = m.group(4)
        return name, cls(other, x, y)

    def evaluate(self, locations: dict[Id, Location]) -> tuple[int, int]:
        dx, dy = locations[self.other].evaluate(locations)
        return self.x + dx, self.y + dy


class Between:
    def __init__(self, first: Id, second: Id):
        self.first = first
        self.second = second

    def __repr__(self) -> str:
        return f"Between({self.first}, {self.second})"

    @classmethod
    def parse(cls: type[Self], line: str) -> tuple[Id, Self] | NoMatch:
        if not (m := re.match(r"(\w+) is between (\w+) and (\w+)", line)):
            return NoMatch()
        name = m.group(1)
        first = m.group(2)
        second = m.group(3)
        return name, cls(first, second)

    def evaluate(self, locations: dict[Id, Location]) -> tuple[int, int]:
        x1, y1 = locations[self.first].evaluate(locations)
        x2, y2 = locations[self.second].evaluate(locations)
        return (x1 + x2) // 2, (y1 + y2) // 2


type Id = str
type Location = At | From | Between


def solve(lines: Iterable[str]) -> tuple[int, int]:
    locations = {}
    for line in lines:
        for typ in (At, From, Between):
            match typ.parse(line):
                case NoMatch():
                    pass
                case name, location:
                    locations[name] = location
                    break
        else:
            raise ValueError(f"Invalid location: {line}")

    return locations["SHOVEL"].evaluate(locations)


if __name__ == "__main__":
    print(solve(fileinput.input()))
