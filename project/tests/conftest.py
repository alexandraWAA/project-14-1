# import pytest
# import sys
# import os
#
# # Добавляем путь к src для импортов
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#
# # Теперь можно импортировать из src.models
# from src.models.product import Product
# from src.models.smartphone import Smartphone
# from src.models.lawn_grass import LawnGrass
# from src.models.category import Category
#
#
# @pytest.fixture
# def sample_product():
#     """Фикстура для создания тестового продукта"""
#     return Product("Тестовый продукт", "Тестовое описание", 1000, 10)
#
#
# @pytest.fixture
# def sample_smartphone():
#     """Фикстура для создания тестового смартфона"""
#     return Smartphone(
#         "Тестовый смартфон",
#         "Тестовое описание",
#         50000,
#         5,
#         3.2,
#         "Test Model",
#         256,
#         "Black"
#     )
#
#
# @pytest.fixture
# def sample_lawn_grass():
#     """Фикстура для создания тестовой газонной травы"""
#     return LawnGrass(
#         "Тестовая трава",
#         "Тестовое описание",
#         1500,
#         20,
#         "Россия",
#         "7 дней",
#         "Зеленый"
#     )
#
#
# @pytest.fixture
# def sample_category():
#     """Фикстура для создания тестовой категории с продуктами"""
#     product1 = Product("Телефон", "Смартфон", 30000, 5)
#     product2 = Product("Наушники", "Беспроводные наушники", 5000, 10)
#     category = Category("Техника", "Разная техника", [product1, product2])
#     return category
#
#
# @pytest.fixture
# def sample_category_with_products():
#     """Фикстура для создания категории с продуктами"""
#     product1 = Product("Телефон", "Смартфон", 30000, 5)
#     product2 = Product("Наушники", "Беспроводные наушники", 5000, 10)
#     category = Category("Категория с товарами", "Описание", [product1, product2])
#     return category
