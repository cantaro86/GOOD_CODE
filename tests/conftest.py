import pytest
from rectangle import Rectangle


@pytest.fixture
def rectangle():
    rect = Rectangle(3, 4)
    return rect
