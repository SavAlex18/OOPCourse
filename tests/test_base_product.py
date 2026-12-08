from src.product import Product


def test_product_mixin(capsys):
    Product("Gadget", "Good Gadget", 5, 1)
    message = capsys.readouterr()
    assert message.out.strip() == "Product, Good Gadget, 5, 1"
