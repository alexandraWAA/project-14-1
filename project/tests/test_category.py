# import pytest
# import sys
# import os
#
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#
# from src.models.category import Category
# from src.models.product import Product
#
#
# class TestCategory:
#     """Тесты для класса Category"""
#
#     def test_category_creation(self, sample_category):
#         """Тест создания категории"""
#         assert sample_category.name == "Техника"
#         assert sample_category.description == "Разная техника"
#
#     def test_category_str(self, sample_category):
#         """Тест строкового представления категории."""
#         expected_str = "Техника, количество продуктов: 2 шт."
#         assert str(sample_category) == expected_str
#
#     def test_category_products_property(self, sample_category):
#         """Тест геттера products."""
#         products_str = sample_category.products
#         assert len(products_str) == 2
#         assert "Телефон" in products_str[0]
#         assert "Наушники" in products_str[1]
#
#     def test_add_product(self, sample_category):
#         """Тест добавления продукта в категорию."""
#         new_product = Product("Планшет", "Планшет для работы", 25000, 8)
#         sample_category.add_product(new_product)
#
#         assert len(sample_category.products) == 3
#         assert "Планшет" in sample_category.products[2]
#
#     def test_category_counters(self):
#         """Тест счетчиков категорий и продуктов."""
#         # Сбросим счетчики для чистоты теста
#         Category.category_count = 0
#         Category.product_count = 0
#
#         cat1 = Category("Категория 1", "Описание 1")
#         cat2 = Category("Категория 2", "Описание 2")
#
#         product1 = Product("Товар 1", "Описание", 100, 2)
#         product2 = Product("Товар 2", "Описание", 200, 3)
#
#         cat1.add_product(product1)
#         cat1.add_product(product2)
#
#         assert Category.category_count == 2
#         assert Category.product_count == 2
#
#
# class TestCategoryIteration:
#     """Тесты для итерации по категории"""
#
#     def test_category_iterable(self, sample_category):
#         """Тест, что по категории можно итерироваться."""
#         products = list(sample_category)
#         assert len(products) == 2
#         assert products[0].name == "Телефон"
#         assert products[1].name == "Наушники"
#
#     def test_category_iteration_multiple_times(self, sample_category):
#         """Тест многократной итерации по категории."""
#         first_iter = [p.name for p in sample_category]
#         second_iter = [p.name for p in sample_category]
#
#         assert first_iter == ["Телефон", "Наушники"]
#         assert second_iter == ["Телефон", "Наушники"]
#         assert first_iter == second_iter
