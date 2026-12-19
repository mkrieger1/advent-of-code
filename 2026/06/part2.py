import fileinput
from typing import Iterable

from part1 import Id, Connections, add_connections, find_border


def solve(lines: Iterable[str]) -> tuple[int, int]:
    connections: Connections = {}
    for line in lines:
        add_connections(line, connections)

    corners = [i for i, c in connections.items() if len(c) == 2]
    assert len(corners) == 4, "expected exactly 4 lights with exactly 2 connections"

    border = find_border(corners[0], connections)
    N = len(border)

    grid = {(0, col): light for col, light in enumerate(border)}
    positions = {light: pos for pos, light in grid.items()}

    for row in range(1, N):
        for col in range(N):
            above_light = grid[row - 1, col]
            this_light = next(
                light for light in connections[above_light]
                if light not in positions
            )
            grid[row, col] = this_light
            positions[this_light] = row, col

    p1 = positions["1"]
    p2 = positions["2"]
    #p3 = positions["3"]

    q1 = [47, 30]
    q2 = [29, 59]
    #q3 = [56, 35]

    # p + offset = q
    offset = q1[0] - p1[0], q1[1] - p1[1]

    dp2 = p2[0] - p1[0], p2[1] - p1[1]
    #dp3 = p3[0] - p1[0], p3[1] - p1[1]

    dq2 = q2[0] - q1[0], q2[1] - q1[1]
    #dq3 = q3[0] - q1[0], q3[1] - q1[1]

    if abs(dp2[0]) == abs(dq2[0]) and abs(dp2[1]) == abs(dq2[1]):
        flip = False
    elif abs(dp2[0]) == abs(dq2[1]) and abs(dp2[1]) == abs(dq2[0]):
        flip = True
    else:
        raise NotImplementedError("more sophisticated way to determine flip")

    if not flip:
        orient = dq2[0] / dp2[0], dq2[1] / dp2[1]
    else:
        orient = dq2[0] / dp2[1], dq2[1] / dp2[0]

    t = positions["2026"]
    t = t[0] + offset[0], t[1] + offset[1]
    t = t[0] - q1[0], t[1] - q1[1]
    if flip:
        t = t[1], t[0]
    t = int(t[0] * orient[0]), int(t[1] * orient[1])
    return t[0] + q1[0], t[1] + q1[1]



if __name__ == "__main__":
    print(solve(fileinput.input()))
