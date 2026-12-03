from src.product import Product


class Category:
    name: str
    description: str
    products: list
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list):
        """Инициализация Category"""
        self.name = name
        self.description = description
        self.__products = products if products is not None else []
        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self):
        """По каждой категории возвращаем общее количество продуктов непонятно в задаче написано"""
        return f"{self.name}, количество продуктов: {sum(product.quantity for product in (self.__products))} шт."

    def add_product(self, product):
        """Изменим метод, чтобы можно было добавить только продукт или его наследников"""
        if isinstance(product, Product):
            self.__products.append(product)
            Category.product_count += 1

    @property
    def products(self):
        product_str = ""
        for product in self.__products:
            product_str += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return product_str
