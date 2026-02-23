# Исправим test_main.py
import pytest
import sys
import os

# Добавляем путь к проекту для импортов
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from project.src.models.product import Product
from project.src.models.smartphone import Smartphone
from project.src.models.lawn_grass import LawnGrass
from project.src.models.category import Category
from project.src.models.base_product import BaseProduct
from project.src.models.product_mixin import ProductMixin


def test_main_imports():
    """Тест проверки импортов"""
    assert Product is not None
    assert Smartphone is not None
    assert LawnGrass is not None
    assert Category is not None
    assert BaseProduct is not None
    assert ProductMixin is not None


def test_product_creation_with_mixin(capsys):
    """Тест создания продукта с миксином"""
    product = Product("Test Product", "Test Description", 100.0, 5)
    captured = capsys.readouterr()
    assert "Создан объект Product" in captured.out
    assert product.name == "Test Product"


def test_smartphone_creation_with_mixin(capsys):
    """Тест создания смартфона с миксином"""
    phone = Smartphone(
        "Test Phone", "Test Description", 50000.0, 3,
        2.8, "Test Model", 128, "Black"
    )
    captured = capsys.readouterr()
    assert "Создан объект Smartphone" in captured.out
    assert phone.model == "Test Model"


def test_lawn_grass_creation_with_mixin(capsys):
    """Тест создания газонной травы с миксином"""
    grass = LawnGrass(
        "Test Grass", "Test Description", 1000.0, 10,
        "Test Country", "7 days", "Green"
    )
    captured = capsys.readouterr()
    assert "Создан объект LawnGrass" in captured.out
    assert grass.country == "Test Country"


def test_category_creation():
    """Тест создания категории"""
    category = Category("Test Category", "Test Description")
    assert category.name == "Test Category"
    assert category.description == "Test Description"


def test_base_product_abstract():
    """Тест что BaseProduct абстрактный"""
    assert BaseProduct.__abstractmethods__ is not None
    assert hasattr(BaseProduct, 'price')
    assert hasattr(BaseProduct, '__str__')
    assert hasattr(BaseProduct, '__add__')
    assert hasattr(BaseProduct, 'is_available')


if __name__ == "__main__":
    pytest.main(["-v", __file__])
