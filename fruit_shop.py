from abc import ABC, abstractmethod
class Fruit(ABC):
    def __init__(self, name: str, prm_price: float, imported: bool=False):
        self.name = name
        self._prm_price = prm_price
        self.imported = imported
    @property
    def prm_price(self):
        return self._prm_price
    @prm_price.setter
    def prm_price(self, value):
        if value < 0:
            raise ValueError("Price can't be negative, silly!")
    @abstractmethod
    def price(self):
        pass
    @abstractmethod
    def package(self):
        pass

    def info(self):
        return f"self.name: {self.name}, price: {self.prm_price}, package: {self.package}"

class Apple(Fruit):
    def price(self):
        if self.imported:
            return self.prm_price * 1.2
        return self.prm_price
    def package(self):
        return "box"

class Banana(Fruit):
    def price(self):
        if self.imported:
            return self.prm_price * 1.3
        return self.prm_price
    def package(self):
        return "chest"

class Orange(Fruit):
    def price(self):
        if self.imported:
            return self.prm_price * 1.4
        return self.prm_price
    def package(self):
        return "box"