from src.product import Product


class Smartphone(Product):
    """Класс Smartphone имеет родителя - Product"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency=None,
        model=None,
        memory=None,
        color=None,
    ):
        """Класс Smartphone имеет родителя - Product, поэтоу расширяем инициализацию
        для суммирования надо предусмотреть ситуацию, что есть дефолтные поля.
        """
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
