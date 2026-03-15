# # Исправим test_product.py
#
#
#
# import pytest
# import sys
# import os
#
# # Добавляем путь к проекту для импортов
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#
# from project.src.models.product import Product
# from project.src.models.smartphone import Smartphone
# from project.src.models.lawn_grass import LawnGrass
# from project.src.models.category import Category
# from project.src.models.base_product import BaseProduct
#
#
# class TestProduct:
#     """Тесты для класса Product"""
#
#     def test_product_creation(self):
#         """Тест создания продукта"""
#         product = Product("Телефон", "Смартфон", 50000, 10)
#         assert product.name == "Телефон"
#         assert product.description == "Смартфон"
#         assert product.price == 50000
#         assert product.quantity == 10
#
#     def test_product_creation_with_mixin(self, capsys):
#         """Тест создания продукта с миксином (проверка вывода)"""
#         Product("Тест", "Описание", 100, 5)
#         captured = capsys.readouterr()
#         assert "Создан объект Product" in captured.out
#
#     def test_price_setter_positive(self):
#         """Тест сеттера цены с положительным значением"""
#         product = Product("Тест", "Описание", 100, 5)
#         product.price = 150
#         assert product.price == 150
#
#     def test_price_setter_negative(self, capsys):
#         """Тест сеттера цены с отрицательным значением"""
#         product = Product("Тест", "Описание", 100, 5)
#         product.price = -50
#         captured = capsys.readouterr()
#         assert "Цена не должна быть меньше или равна нулю" in captured.out
#         assert product.price == 100  # Цена не изменилась
#
#     def test_product_addition(self):
#         """Тест сложения продуктов"""
#         product1 = Product("Товар 1", "Описание", 100, 2)
#         product2 = Product("Товар 2", "Описание", 200, 3)
#         total = product1 + product2
#         assert total == (100 * 2) + (200 * 3)
#
#     def test_product_addition_with_wrong_type(self):
#         """Тест сложения с неправильным типом"""
#         product = Product("Товар", "Описание", 100, 2)
#         with pytest.raises(TypeError):
#             _ = product + "строка"
#
#     def test_is_available(self):
#         """Тест проверки наличия"""
#         product = Product("Товар", "Описание", 100, 5)
#         assert product.is_available() is True
#
#         product.quantity = 0
#         assert product.is_available() is False
#
#
# class TestSmartphone:
#     """Тесты для класса Smartphone"""
#
#     def test_smartphone_creation(self):
#         """Тест создания смартфона"""
#         phone = Smartphone(
#             "iPhone 14", "Флагманский смартфон", 90000, 5,
#             3.2, "14 Pro", 256, "Черный"
#         )
#         assert phone.name == "iPhone 14"
#         assert phone.performance == 3.2
#         assert phone.model == "14 Pro"
#         assert phone.memory == 256
#         assert phone.color == "Черный"
#
#     def test_smartphone_str(self):
#         """Тест строкового представления смартфона"""
#         phone = Smartphone(
#             "iPhone 14", "Флагманский смартфон", 90000, 5,
#             3.2, "14 Pro", 256, "Черный"
#         )
#         expected = "iPhone 14, 90000 руб. Остаток: 5 шт. | 14 Pro, 3.2GHz, 256GB, Черный"
#         assert str(phone) == expected
#
#
# class TestLawnGrass:
#     """Тесты для класса LawnGrass"""
#
#     def test_lawn_grass_creation(self):
#         """Тест создания газонной травы"""
#         grass = LawnGrass(
#             "Газон универсальный", "Для любых участков", 1500, 20,
#             "Россия", "7-14 дней", "Зеленый"
#         )
#         assert grass.name == "Газон универсальный"
#         assert grass.country == "Россия"
#         assert grass.germination_period == "7-14 дней"
#         assert grass.color == "Зеленый"
#
#     def test_lawn_grass_str(self):
#         """Тест строкового представления газонной травы"""
#         grass = LawnGrass(
#             "Газон универсальный", "Для любых участков", 1500, 20,
#             "Россия", "7-14 дней", "Зеленый"
#         )
#         expected = "Газон универсальный, 1500 руб. Остаток: 20 шт. | Россия, всходит через 7-14 дней, Зеленый"
#         assert str(grass) == expected
#
#
# class TestCategory:
#     """Тесты для класса Category"""
#
#     def test_category_creation(self):
#         """Тест создания категории"""
#         category = Category("Электроника", "Разные электронные товары")
#         assert category.name == "Электроника"
#         assert category.description == "Разные электронные товары"
#
#     def test_add_product(self):
#         """Тест добавления продукта в категорию"""
#         category = Category("Электроника", "Разные электронные товары")
#         product = Product("Телефон", "Смартфон", 50000, 10)
#
#         category.add_product(product)
#         assert len(category.products) == 1
#         assert "Телефон" in category.products[0]
#
#
# def test_abstract_class_instantiation():
#     """Тест невозможности создания экземпляра абстрактного класса"""
#     with pytest.raises(TypeError):
#         BaseProduct("Тест", "Описание", 100, 5)
#
#
# if __name__ == "__main__":
#     pytest.main(["-v"])
