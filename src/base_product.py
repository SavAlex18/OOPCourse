from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """ Абстрактный класс """
    @abstractmethod
    def __init__(self, name, description, price, quantity):
        pass


class ProductMixinLog:
    """Класс Миксин, сделаем здесь"""
    ID = 1

    def __init__(self):
        self.id = self.ID
        ProductMixinLog.ID = ProductMixinLog.ID + 1
        print(repr(self))

    def __repr__(self):
        return f"{self.__class__.__name__}, {self.description}, {self.price}, {self.quantity}"
