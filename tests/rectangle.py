#  In pre-commit-config I excluded this file from the
#  name-tests-test
#  It is not possible to import from parent dir, so I added it here.
#  In a real library I install with "pip install -e ."


def area_rect(b, h):
    """Computes area"""

    return b * h


class Rectangle:
    call_number = 0

    def __init__(self, base, height):
        self._base = base
        self._height = height
        Rectangle.call_number += 1  # static variable
        print(self.__class__.__name__, " created. ID: ", id(self))

    def __del__(self):
        pass

    @property
    def base(self):
        return self._base

    @property
    def height(self):
        return self._height

    def area(self):
        return self._base * self._height

    def perimeter(self):
        return 2 * (self._base + self._height)
