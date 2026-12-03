from textwrap import dedent

EXAMPLES1 = """
#...#
.....
.....
.....
#...#

.#..#
.....
.....
.#..#
.....

.....
.....
.##..
.##..
.....

#.###
.##.#
##.##
.#.#.
.##.#
"""

EXAMPLES2 = """
#..#
.##.
.##.
#..#

#...#
.....
..#.#
.....
#.#.#

#...#..
.......
..#...#
.......
#...#..
.......
..#...#

.##..
.##.#
.....
#.##.
..##.
"""

EXAMPLE5 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

EXAMPLE30 = """
#####
#####
#####
#####
#####
"""


def make_examples(literal: str) -> list[list[str]]:
    return [part.strip().splitlines() for part in dedent(literal).split("\n\n")]


def part1():
    """
    >>> from part1 import solve
    >>> ex1 = make_examples(EXAMPLES1)
    >>> solve(ex1[0])
    1
    >>> solve(ex1[1])
    1
    >>> solve(ex1[2])
    1
    >>> solve(ex1[3])
    1
    >>> ex2 = make_examples(EXAMPLES2)
    >>> solve(ex2[0])
    2
    >>> solve(ex2[1])
    2
    >>> solve(ex2[2])
    2
    >>> solve(ex2[3])
    2
    >>> ex5 = make_examples(EXAMPLE5)
    >>> solve(ex5[0])
    5
    >>> ex30 = make_examples(EXAMPLE30)
    >>> solve(ex30[0])
    30
    """


EXAMPLES2_1 = """
#...#
.....
.....
.....
#...#

.#...
....#
.....
#....
...#.

..#..
.....
#...#
.....
..#..

....#..
.......
#......
.......
......#
.......
..#....
"""

EXAMPLES2_6 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#

..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

EXAMPLES2_5 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

EXAMPLES2_196 = """
#######
#######
#######
#######
#######
#######
#######
"""


def part2():
    """
    >>> from part2 import solve
    >>> ex1 = make_examples(EXAMPLES2_1)
    >>> solve(ex1[0])
    1
    >>> solve(ex1[1])
    1
    >>> solve(ex1[2])
    1
    >>> solve(ex1[3])
    1
    >>> ex6 = make_examples(EXAMPLES2_6)
    >>> solve(ex6[0])
    6
    >>> solve(ex6[1])
    6
    >>> ex5 = make_examples(EXAMPLES2_5)
    >>> solve(ex5[0])
    5
    >>> ex196 = make_examples(EXAMPLES2_196)
    >>> solve(ex196[0])
    196
    """
