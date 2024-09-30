from enum import Enum
from enum import auto

# from typing import Tuple  # old
from typing import Any
from typing import Union

import numpy as np


def calc_average(numbers: tuple[int, int, int]):  # <-- focus here
    """
    Args:
        numbers: meant to be a tuple filled with only three integers
    """
    ...


def calc_sum(numbers: tuple[int, ...]):  # <-- focus here
    """
    Args:
        numbers: meant to be a tuple full of only integers
    """
    ...


class Foo(object):
    def __init__(self):
        self._bar = 0

    @property
    def bar(self):
        return self._bar + 5


x = Foo()
print(x.bar)
print("equivalent to: ", type(x).bar.__get__(x, type(x)))
print(type(x))
print(type(x.bar))  # it calls the __get__ method

print("Is this an ellipsis? ", ... is Ellipsis)
print(Ellipsis)

np_names = np.array(["sam", "jose", "elef", "robbin"])
names = [_ for _ in np_names]

try:
    print(names[...])  # Error
except TypeError:
    print("No ellipsis for lists, only ndarrays")

#  np.array has some implementation for dealing with ... as a slicing operation.
print(np_names[...])


class MyList(list):
    def __init__(self, values: list) -> None:
        self.values = values

    def __getitem__(self, no) -> Union[list[Any], Any]:
        if no is Ellipsis:
            return self.values

        return self.values[no]

        # raise IndexError('Index out of range.')


names2 = MyList(names)

print(names2[3])
try:
    print(names2[4])
except IndexError:
    pass
print(names2[...])


class Season(Enum):
    WINTER, SPRING, SUMMER, FALL = range(1, 5)
    EXTRA = auto()


# print(list(Season))
print(Season["EXTRA"])
print(Season.EXTRA.name, Season.EXTRA.value)

for i in Season:
    print(i)


## Shows both exceptions
# try:
#     result = 42 / 0
# except Exception as error:
#    raise ValueError("operation not allowed") from error

## Suppress the first exception

try:
    try:
        result = 42 / 0
    except Exception:
        raise ValueError("operation not allowed") from None
except ValueError as err:
    print(err)
