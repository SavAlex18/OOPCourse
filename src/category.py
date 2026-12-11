from product import Product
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


    @property
    def products_list(self):
        """Добавил возврат списка продуктов из категории
            иначе никак не получалось у меня
        """
        return self.__products  #list(self.__products)


    def calc_average_price(self):
        """новый метод, который подсчитывает средний ценник всех товаров.
            через try/except не лучше, на мой взгляд.
        """
        try:
            average_price = sum(product.price * product.quantity for product in self.products_list) / len(self.products_list)
        except ZeroDivisionError:
            average_price = 0
        return average_price    #sum(product.price * product.quantity for product in self.products_list) / len(self.products_list) if len(self.products_list) > 0 else 0


if __name__ == '__main__':
    pr1 = Product("LG TV", "LG TV 23'", 2, 2)
    pr2 = Product("Gadget", "Good Gadget", 5, 1)
    cat1 = Category("Difference", "Some Gadgets'", [pr1, pr2])
    print(cat1.calc_average_price())
