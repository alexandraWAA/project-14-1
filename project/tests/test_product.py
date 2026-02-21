import pytest
from project.tests.conftest import sample_product, sample_product2


class TestProduct:
    """Тесты для класса Product."""

    def test_product_creation(self, sample_product):
        """Тест создания продукта."""
        assert sample_product.name == "Телефон"
        assert sample_product.description == "Смартфон"
        assert sample_product.price == 30000
        assert sample_product.quantity == 5

    def test_product_str(self, sample_product):
        """Тест строкового представления продукта."""
        expected_str = "Телефон, 30000 руб. Остаток: 5 шт."
        assert str(sample_product) == expected_str

    def test_product_add(self, sample_product, sample_product2):
        """Тест сложения продуктов."""
        # 30000*5 + 5000*10 = 150000 + 50000 = 200000
        expected_sum = 30000 * 5 + 5000 * 10
        assert sample_product + sample_product2 == expected_sum

    def test_product_add_different_types(self, sample_product):
        """Тест сложения продуктов разных типов (должно вызывать ошибку)."""
        with pytest.raises(TypeError):
            sample_product + "строка"

    def test_price_setter_positive(self, sample_product):
        """Тест сеттера цены с положительным значением."""
        sample_product.price = 35000
        assert sample_product.price == 35000

    def test_price_setter_negative(self, sample_product, capsys):
        """Тест сеттера цены с отрицательным значением."""
        sample_product.price = -1000
        captured = capsys.readouterr()
        assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"
        assert sample_product.price == 30000  # Цена не должна измениться

    def test_price_setter_zero(self, sample_product, capsys):
        """Тест сеттера цены с нулевым значением."""
        sample_product.price = 0
        captured = capsys.readouterr()
        assert captured.out.strip() == "Цена не должна быть нулевая или отрицательная"
        assert sample_product.price == 30000  # Цена не должна измениться