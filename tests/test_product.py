import pytest

from src.product import Product


def test_product_init(first_product):
    """Тест инициализации объекта product"""
    assert first_product.name == "Gadget"
    assert first_product.description == "Good Gadget"
    assert first_product.price == 5
    assert first_product.quantity == 1


def test_product_init_and_getter(first_product):
    """Проверка инициализации и работы геттера price."""
    assert first_product.name == "Gadget"
    assert first_product.description == "Good Gadget"
    assert first_product.price == 5  # Читаем через @property
    assert first_product.quantity == 1


def test_product_setter_valid():
    """Проверка установки валидной цены через сеттер."""
    prod = Product("Test", "Desc", 10, 1)
    prod.price = 20
    assert prod.price == 20


def test_product_setter_invalid():
    """Проверка, что сеттер отклоняет нулевую или отрицательную цену."""
    prod = Product("Test", "Desc", 10, 1)

    # Попытка установить 0
    prod.price = 0
    assert prod.price == 10  # Цена не должна измениться

    # Попытка установить отрицательное значение
    prod.price = -5
    assert prod.price == 10  # Цен


def test_new_product_valid():
    """Создание продукта через dict с валидными данными."""
    data = {"name": "Phone", "description": "Smartphone", "price": 500, "quantity": 10}
    prod = Product.new_product(data)

    assert isinstance(prod, Product)
    assert prod.name == "Phone"
    assert prod.price == 500
    assert prod.quantity == 10


def test_new_product_missing_keys():
    """Создание продукта, если в словаре не хватает ключей."""
    data = {"name": "Phone"}  # остальные поля None
    prod = Product.new_product(data)

    assert prod.name == "Phone"
    assert prod.description is None
    assert prod.price is None
    assert prod.quantity is None


def test_product_setter_invalid_message(capsys):
    prod = Product("Test", "Desc", 100, 1)
    prod.price = -10
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


# New tests
def test_product_add_basic(first_product, second_product):
    """Сложение двух товаров: цена — средневзвешенная по количеству."""
    result = first_product + second_product
    assert isinstance(result, Product)
    assert result.name == "Gadget + LG TV"
    assert result.description == "Сводка"
    # (5*1 + 2*2) / (1+2) = 9/3 = 3.0
    assert result.price == 3.0
    assert result.quantity == 3


def test_product_add_commutative(first_product, second_product):
    """Порядок слагаемых не влияет на итоговую цену и количество."""
    r1 = first_product + second_product
    r2 = second_product + first_product
    assert r1.price == r2.price
    assert r1.quantity == r2.quantity


def test_product_add_not_product_direct(first_product):
    """__add__ с не-Product возвращает TypeError, а не Product."""
    with pytest.raises(TypeError):
        Product.__add__(first_product, 5)


def test_product_str(first_product):
    """__str__ товара: имя, цена, остаток."""
    assert str(first_product) == "Gadget 5 руб. Остаток 1 шт."


def test_product_zero_quantity():
    # prod = Product("Test", "Desc", 100, 0)
    with pytest.raises(ValueError) as e:
        Product("Test", "Desc", 100, 0)
        assert e == "Товар с нулевым количеством не может быть добавлен"
