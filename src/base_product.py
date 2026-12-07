from abc import ABC, abstractmethod

class BaseProduct(ABC):

    @abstractmethod
    def __init__(self, name, description, price, quantity):
        pass


class ProductMixinLog:

    ID = 1

    def __init__(self):
        self.id = self.ID
        ProductMixinLog.ID = ProductMixinLog.ID + 1
        self.product_log()

    def product_log(self):
        print(f'{self.__class__.__name__}, {self.description}, {self.price}, {self.quantity}')