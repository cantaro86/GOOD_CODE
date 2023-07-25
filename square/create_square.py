class SquareError(Exception):
    """Exception raised for errors in the square edge."""

    def __init__(self, val, message="Invalid square edge: "):
        self.message = message
        super().__init__(self.message, val)


class Square:
    """Square class."""

    def __init__(self, edge):
        self.edge = edge

    def __del__(self):
        pass

    def to_int(self, val):
        """Convert input to int."""
        try:
            out = int(val)
            return out
        except ValueError:
            raise SquareError(val, "Edge input is not a number")

    @property
    def edge(self):
        return self._edge

    @edge.setter
    def edge(self, value):
        value = self.to_int(value)
        if value >= 0:
            self._edge = value
        else:
            raise SquareError(value, "Edge input must be positive")

    def area(self):
        """Calculates the area of the square."""
        return self._edge * self._edge

    def perimeter(self):
        """Calculates the perimeter of the square."""
        return 4 * self.edge
