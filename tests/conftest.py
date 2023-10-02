import pytest

from .rectangle import Rectangle

# Need to use the relative import otherwise pytest searches for the package

# In this example we have a flat structure where everythong is inside the folder tests
# it is better to keep only tests (and maybe conftest.py) in the test folder.
# Not rectangle.py


@pytest.fixture
def rectangle():
    rect = Rectangle(3, 4)
    return rect
