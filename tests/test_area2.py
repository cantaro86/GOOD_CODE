# Some testing examples
# Using pytest

# pytest --cov-branch --cov=. --cov-report html tests/

import math

import pytest

from .rectangle import Rectangle
from .rectangle import area_rect


def test_area():
    assert area_rect(4, 5) == 20, "Should be 20"


@pytest.mark.boundary
def test_perimeter():
    rectangle = Rectangle(8, 2)
    assert rectangle.perimeter() == 20, "Should be 20"


@pytest.mark.parametrize(
    "dimensions, result",
    [((1, 1), 1), ((2, 2), 4), ((100, 2), 200), ((5, 0), 0)],
)
def test_areas(dimensions, result):
    assert area_rect(*dimensions) == result


# this one uses the fixture in conftest.py
def test_diagonal(rectangle):
    assert math.sqrt(rectangle.base**2 + rectangle.height**2) == 5


@pytest.mark.xfail
@pytest.mark.boundary
def test_base_equal_height(rectangle):
    assert rectangle.base == rectangle.height
