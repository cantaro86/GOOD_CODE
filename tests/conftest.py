import pytest

from testing import Rectangle


@pytest.fixture
def rectangle():
    rect = Rectangle(3, 4)
    return rect
