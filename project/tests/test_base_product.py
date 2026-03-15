# # Добавим тесты для BaseProduct через его наследников
# import pytest
# import sys
# import os
#
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#
# from project.src.models.base_product import BaseProduct
# from project.src.models.product import Product
#
#
# class TestBaseProduct:
#     """Тесты для абстрактного класса BaseProduct"""
#
#     def test_base_product_cannot_be_instantiated(self):
#         """Тест, что нельзя создать экземпляр абстрактного класса"""
#         with pytest.raises(TypeError):
#             BaseProduct("Тест", "Описание", 100, 5)
#
#     def test_base_product_abstract_methods(self):
#         """Тест наличия абстрактных методов"""
#         assert hasattr(BaseProduct, 'price')
#         assert hasattr(BaseProduct, '__str__')
#         assert hasattr(BaseProduct, '__add__')
#         assert hasattr(BaseProduct, 'is_available')
#
#         assert BaseProduct.price.__isabstractmethod__
#         assert BaseProduct.__str__.__isabstractmethod__
#         assert BaseProduct.__add__.__isabstractmethod__
#         assert BaseProduct.is_available.__isabstractmethod__
#
#     def test_product_inherits_from_base(self):
#         """Тест наследования Product от BaseProduct"""
#         assert issubclass(Product, BaseProduct)
#
#     def test_base_product_properties_in_product(self):
#         """Тест, что Product реализует все абстрактные методы"""
#         product = Product("Тест", "Описание", 100, 5)
#
#         # Проверяем реализацию абстрактных методов
#         assert hasattr(product, 'price')
#         assert hasattr(product, '__str__')
#         assert hasattr(product, '__add__')
#         assert hasattr(product, 'is_available')
#
#         # Проверяем, что методы работают
#         assert product.price == 100
#         assert str(product) is not None
#         assert product.is_available() is True
#
#     def test_base_product_private_price(self):
#         """Тест работы private атрибута __price в BaseProduct"""
#         product = Product("Тест", "Описание", 100, 5)
#
#         # Проверяем, что __price доступен через name mangling
#         assert hasattr(product, '_BaseProduct__price')
#         assert product._BaseProduct__price == 100
#
#         # Меняем цену через сеттер
#         product.price = 200
#         assert product._BaseProduct__price == 200
