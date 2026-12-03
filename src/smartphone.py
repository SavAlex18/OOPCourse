from src.product import Product

class Smartphone(Product):
    """Класс Smartphone имеет родителя - Product"""


    def __init__(self, name: str, description: str, price: float, quantity: int, efficiency=None, model=None, memory=None, color=None):
        """Класс Smartphone имеет родителя - Product, поэтоу расширяем инициализацию
            для суммирования надо предусмотреть ситуацию, что есть дефолтные поля.
        """
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


if __name__ == "__main__":
    pr1 = Product("LG TV", "Wide TV", 100, 1)
    sm1 = Smartphone("Samsung Note", "Note", 50, 2, 11, "NNN", 128, "red")
    pr2 = Product("Sony TV", "Wide TV", 200, 2)
    sm2 = Smartphone("Xiaome Note", "Note", 40, 2, 11, "XXX", 256, "blue")

    print(pr1 + pr2)
    print(sm1 + sm2)

    # print(pr1 + sm1)


