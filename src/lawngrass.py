from src.product import Product


class LawnGrass(Product):

    def __init__(
        self, name: str, description: str, price: float, quantity, country=None, germination_period=0, color=None
    ) -> None:
        """Инициализация класса LawnGrass"""
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


if __name__ == "__main__":
    gr = LawnGrass("Alp grass", "Alp grass", 15, "8", "Austria", 5, "green")
