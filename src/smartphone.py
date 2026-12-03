from src.product import Product

class Smartphone(Product):
    """Класс Smartphone имеет родителя - Product"""


    def __init__(self, name: str, description: str, price: float, quantity: int, efficiency: float, model: str, memory: str, color: str):
        """Класс Smartphone имеет родителя - Product, поэтоу расширяем инициализацию"""
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color
        

