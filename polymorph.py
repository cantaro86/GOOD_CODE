from abc import ABC
from abc import abstractmethod
from typing import Any
from typing import Optional
from typing import overload


class Polygon(ABC):
    @abstractmethod
    def noofsides(self):  # Ellipses
        ...


class Triangle(Polygon):
    # overriding abstract method
    def noofsides(self):
        print("I have 3 sides")


class Pentagon(Polygon):
    # overriding abstract method
    def noofsides(self):
        print("I have 5 sides")


class Hexagon(Polygon):
    # overriding abstract method
    def noofsides(self):
        print("I have 6 sides")


# Driver code
R = Triangle()
P = Pentagon()
K = Hexagon()

polygons = [R, P, K]

for p in polygons:
    p.noofsides()


try:
    P = Polygon()
except TypeError:
    print("Abstract class can't be instantiated")
else:
    P.noofsides()


class A(object):
    @overload
    def stackoverflow(self) -> None:
        pass

    @overload
    def stackoverflow(self, i: Any) -> None:
        pass

    def stackoverflow(self, i: Optional[Any] = None) -> None:
        if not i:
            print("first method")
        else:
            print("second method", i)


ob = A()
ob.stackoverflow()
ob.stackoverflow(2)
