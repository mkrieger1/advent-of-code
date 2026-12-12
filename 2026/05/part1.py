from __future__ import annotations

import fileinput
import re
from typing import assert_never, Self


class NoMatch(Exception):
    pass


class AppendButton:
    def __init__(self, digit: int):
        self.digit = digit

    @classmethod
    def parse(cls: type[Self], txt: str) -> Self:
        if not (m := re.match(r"\[(\d+)\]", txt)):
            raise NoMatch
        return cls(int(m.group(1)))

    def __str__(self) -> str:
        return f"[{self.digit}]"


class MultiplyButton:
    def __init__(self, value: int):
        self.value = value

    @classmethod
    def parse(cls: type[Self], txt: str) -> Self:
        if not (m := re.match(r"\[\*(\d+)\]", txt)):
            raise NoMatch
        return cls(int(m.group(1)))

    def __str__(self) -> str:
        return f"[*{self.value}]"


class DivideButton:
    def __init__(self, value: int):
        self.value = value

    @classmethod
    def parse(cls: type[Self], txt: str) -> Self:
        if not (m := re.match(r"\[/(\d+)\]", txt)):
            raise NoMatch
        return cls(int(m.group(1)))

    def __str__(self) -> str:
        return f"[/{self.value}]"


class ReplaceButton:
    def __init__(self, source: int, target: int):
        self.source = source
        self.target = target

    @classmethod
    def parse(cls: type[Self], txt: str) -> Self:
        if not (m := re.match(r"\[(\d+)->(\d+)\]", txt)):
            raise NoMatch
        return cls(int(m.group(1)), int(m.group(2)))

    def __str__(self) -> str:
        return f"[{self.source}->{self.target}]"


class OctalButton:
    @classmethod
    def parse(cls: type[Self], txt: str) -> Self:
        if not txt == "[oct]":
            raise NoMatch
        return cls()

    def __str__(self) -> str:
        return "[oct]"


class BackspaceButton:
    @classmethod
    def parse(cls: type[Self], txt: str) -> Self:
        if not txt == "[bksp]":
            raise NoMatch
        return cls()

    def __str__(self) -> str:
        return "[bksp]"


BUTTON_TYPES: list[type[Button]] = [
    AppendButton, MultiplyButton, DivideButton,
    ReplaceButton, OctalButton, BackspaceButton
]
type Button = (
    AppendButton | MultiplyButton | DivideButton
    | ReplaceButton | OctalButton | BackspaceButton
)


class Number:
    def __init__(self, *digits: int):
        self._digits = list(digits)

    def __repr__(self) -> str:
        return "Number({digits})".format(digits=", ".join(map(str, self._digits)))

    def __str__(self) -> str:
        return str(self.value)

    @property
    def value(self) -> int:
        if not self._digits:
            return 0
        return int("".join(map(str, self._digits)))

    def apply(self, button: Button) -> None:
        match button:
            case AppendButton(digit=digit):
                self._digits.append(digit)
            case MultiplyButton(value=value):
                new_value = self.value * value
                if new_value == 0:
                    self._digits.clear()
                else:
                    self._digits = [int(d) for d in str(new_value)]
            case DivideButton(value=value):
                new_value = self.value // value
                if new_value == 0:
                    self._digits.clear()
                else:
                    self._digits = [int(d) for d in str(new_value)]
            case ReplaceButton(source=s, target=t):
                self._digits = [t if d == s else d for d in self._digits]
            case OctalButton():
                if (v := self.value) != 0:
                    self._digits = [int(d) for d in f"{v:o}"]
            case BackspaceButton():
                self._digits = self._digits[-1:]
            case other:
                assert_never(other)


def parse_button(txt: str) -> Button:
    for B in BUTTON_TYPES:
        try:
            return B.parse(txt)
        except NoMatch:
            continue
    else:
        raise ValueError(f"Invalid input: {txt}")


def parse_buttons(line: str) -> list[Button]:
    return [parse_button(txt) for txt in line.strip().split()]


def solve(line: str) -> int:
    available_buttons = parse_buttons(line)
    print([str(b) for b in available_buttons])
    raise NotImplementedError


if __name__ == "__main__":
    line = fileinput.input().readline()
    print(solve(line))
