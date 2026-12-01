import fileinput
import functools
import operator
from collections import Counter


numbers = Counter(int(line) for line in fileinput.input())

result = functools.reduce(
    operator.mul,
    (number for number, count in numbers.most_common(3)),
    1
)

print(result)
