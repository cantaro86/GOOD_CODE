class Square:
    """Square class."""

    def __init__(self, edge):
        self._edge = edge

    def __del__(self):
        pass

    @property
    def edge(self):
        return self._edge

    def area(self):
        """Calculates the area of the square."""
        return self._edge * self._edge

    def perimeter(self):
        """Calculates the perimeter of the square."""
        return 4 * self.edge
