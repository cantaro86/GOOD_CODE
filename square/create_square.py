class Square:
    def __init__(self, edge):
        self._edge = edge

    def __del__(self):
        pass

    @property
    def edge(self):
        return self._edge

    def area(self):
        return self._edge * self._edge

    def perimeter(self):
        return 4 * self.edge
