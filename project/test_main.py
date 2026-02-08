"""
test_main.py
Тесты для классов Product и Category.
"""

import pytest
from main import Product, Category


@pytest.fixture
def sample_product():
    """Фикстура для создания тестового товара."""
    return Product(
        name="Тестовый товар",
        description="Описание тестового товара",
        price=1000.0,
        quantity=5
    )


@pytest.fixture
def sample_category(sample_product):
    """Фикстура для создания тестовой категории."""
    return Category(
        name="Тестовая категория",
        description="Описание тестовой категории",
        products=[sample_product]
    )


class TestProduct:
    """Тесты для класса Product."""

    def test_product_initialization(self, sample_product):
        """Тест корректности инициализации товара."""
        assert sample_product.name == "Тестовый товар"
        assert sample_product.description == "Описание тестового товара"
        assert sample_product.price == 1000.0
        assert sample_product.quantity == 5

    def test_product_str_method(self, sample_product):
        """Тест строкового представления товара."""
        expected = "Тестовый товар, 1000.0 руб. Остаток: 5 шт."
        assert str(sample_product) == expected


class TestCategory:
    """Тесты для класса Category."""

    def test_category_initialization(self, sample_category, sample_product):
        """Тест корректности инициализации категории."""
        assert sample_category.name == "Тестовая категория"
        assert sample_category.description == "Описание тестовой категории"
        assert len(sample_category.products) == 1
        assert sample_category.products[0] == sample_product

    def test_category_str_method(self, sample_category):
        """Тест строкового представления категории."""
        expected = "Тестовая категория, количество продуктов: 1"
        assert str(sample_category) == expected

    def test_category_count(self):
        """Тест подсчета количества категорий."""
        # Сбрасываем счетчик для чистоты теста
        Category.category_count = 0
        Category.product_count = 0

        product1 = Product("Товар1", "Описание1", 100, 10)
        category1 = Category("Категория1", "Описание1", [product1])

        product2 = Product("Товар2", "Описание2", 200, 20)
        category2 = Category("Категория2", "Описание2", [product1, product2])

        assert Category.category_count == 2

    def test_product_count(self):
        """Тест подсчета количества продуктов."""
        # Сбрасываем счетчик для чистоты теста
        Category.category_count = 0
        Category.product_count = 0

        product1 = Product("Товар1", "Описание1", 100, 10)
        product2 = Product("Товар2", "Описание2", 200, 20)
        product3 = Product("Товар3", "Описание3", 300, 30)

        category1 = Category("Категория1", "Описание1", [product1, product2])
        category2 = Category("Категория2", "Описание2", [product3])

        assert Category.product_count == 3

    def test_add_product(self, sample_category):
        """Тест добавления товара в категорию."""
        initial_count = len(sample_category.products)
        initial_total = Category.product_count

        new_product = Product("Новый товар", "Описание", 500, 3)
        sample_category.add_product(new_product)

        assert len(sample_category.products) == initial_count + 1
        assert Category.product_count == initial_total + 1
        assert sample_category.products[-1] == new_product


if __name__ == "__main__":
    pytest.main([__file__, "-v"])