import pytest


def test_smartphone(first_smartphone):
    """Инициализация смартфонов проходит"""
    assert first_smartphone.name == "Samsung Note"
    assert first_smartphone.description == "Note"
    assert first_smartphone.price == 50
    assert first_smartphone.quantity == 2
    assert first_smartphone.efficiency == 11
    assert first_smartphone.model == "NNN"
    assert first_smartphone.memory == 128
    assert first_smartphone.color == "red"


def test_smartphone_add_right(first_smartphone, second_smartphone):
    """Одинаковый класс складывается"""
    result = str(first_smartphone + second_smartphone)
    assert result == "Samsung Note + Xiaome Note 45.0 руб. Остаток 4 шт."


def test_smartphone_add_wrong(first_smartphone, first_lawngrass):
    """Сложение разных классов падает с TypeError"""
    with pytest.raises(TypeError):
        str(first_smartphone + first_lawngrass)
