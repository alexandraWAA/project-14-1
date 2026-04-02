"""
Конфигурация тестов и фикстуры.
"""

import pytest
from src.models.product import Product
from src.models.category import Category


@pytest.fixture
def sample_product() -> Product:
    """Фикстура для создания тестового товара."""
    return Product(
        name="Тестовый товар",
        description="Описание тестового товара",
        price=1000.0,
        quantity=5
    )


@pytest.fixture
def sample_category(sample_product: Product) -> Category:
    """Фикстура для создания тестовой категории."""
    return Category(
        name="Тестовая категория",
        description="Описание тестовой категории",
        products=[sample_product]
    )


@pytest.fixture
def reset_category_count():
    """Фикстура для сброса счетчиков категорий перед тестом."""
    original_category_count = Category.category_count
    original_product_count = Category.product_count

    Category.category_count = 0
    Category.product_count = 0

    yield

    Category.category_count = original_category_count
    Category.product_count = original_product_count