from src.base_product import BaseProduct, ProductMixinLog


class Product(ProductMixinLog, BaseProduct):
    name: str
    description: str
    price: float
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity) -> None:
        """Инициализация объекта
            20261210 Добавлен raise ValueError('Товар с нулевым количеством не может быть добавлен')
        """
        self.name = name
        self.description = description
        self.__price = price
        if quantity != 0:
            self.quantity = quantity
        else:
            raise ValueError('Товар с нулевым количеством не может быть добавлен')
        super().__init__()

    def __str__(self):
        return f"{self.name} {self.price} руб. Остаток {self.quantity} шт."

    def __add__(self, other):
        """Реализация сложения товаров. Т.е., количество * цену для всех товаров
        На мой взгляд, сама постановка задачи неправильная, что приводит к
            более сложной реализации, и, как следствие, более сложному коду, а чем сложнее код, тем больше
            вероятность ошибок
        Для задания 16.1 поправлено - складываем только одинаковые классы, если классы не совпадают, ошибка
        """
        # if not (isinstance(other, Product)):
        #     return NotImplemented
        if type(self) is not type(other):
            raise TypeError
        total_quantity = self.quantity + other.quantity
        total_cost = self.price * self.quantity + other.price * other.quantity
        avg_price = total_cost / total_quantity if total_quantity else 0.0
        return self.__class__(
            name=f"{self.name} + {other.name}", description="Сводка", price=avg_price, quantity=total_quantity
        )

    @property
    def price(self):
        """Геттер для price"""
        return self.__price

    @price.setter
    def price(self, value):
        """Сеттер для price, если цена==0 или меньше, то значение игнорируется"""
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
            return
        self.__price = value

    @classmethod
    def new_product(cls, prod_new: dict) -> "Product":
        """Метод класса дял добавления продукта"""
        name = prod_new.get("name", None)
        description = prod_new.get("description", None)
        price = prod_new.get("price", None)
        quantity = prod_new.get("quantity", None)
        return Product(name, description, price, quantity)

if __name__ == '__main__':
    Product("Gadget", "Good Gadget", 5, 5)
    Product("Gadget", "Good Gadget", 5, 0)
