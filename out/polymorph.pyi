import abc
from abc import ABC
from abc import abstractmethod
from typing import Any
from typing import overload

from _typeshed import Incomplete

class Polygon(ABC, metaclass=abc.ABCMeta):
    @abstractmethod
    def noofsides(self): ...

class Triangle(Polygon):
    def noofsides(self) -> None: ...

class Pentagon(Polygon):
    def noofsides(self) -> None: ...

class Hexagon(Polygon):
    def noofsides(self) -> None: ...

R: Incomplete
K: Incomplete
P: Incomplete

class A:
    @overload
    def stackoverflow(self) -> None: ...
    @overload
    def stackoverflow(self, i: Any) -> None: ...

ob: Incomplete

# This is a stub file automatically generated
# stub files are pyi file where i is for interface
# >>  stubgen polymorph.py
