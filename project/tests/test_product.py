# """
# Тесты для класса Product.
# """
#
# import pytest
# from src.models.product import Product
#
#
# class TestProduct:
#     """Тесты для класса Product."""
#
#     def test_product_initialization_success(self):
#         """Тест успешной инициализации товара."""
#         # Act
#         product = Product(
#             name="Тестовый товар",
#             description="Описание тестового товара",
#             price=1000.0,
#             quantity=5
#         )
#
#         # Assert
#         assert product.name == "Тестовый товар"
#         assert product.description == "Описание тестового товара"
#         assert product.price == 1000.0
#         assert product.quantity == 5
#
#     def test_product_initialization_negative_price(self):
#         """Тест инициализации товара с отрицательной ценой."""
#         # Act & Assert
#         with pytest.raises(ValueError, match="Цена не может быть отрицательной"):
#             Product("Товар", "Описание", -100, 5)
#
#     def test_product_initialization_negative_quantity(self):
#         """Тест инициализации товара с отрицательным количеством."""
#         # Act & Assert
#         with pytest.raises(ValueError, match="Количество не может быть отрицательным"):
#             Product("Товар", "Описание", 100, -5)
#
#     def test_product_str_method(self):
#         """Тест строкового представления товара."""
#         # Arrange
#         product = Product("Ноутбук", "Игровой ноутбук", 89999.99, 3)
#
#         # Act
#         result = str(product)
#
#         # Assert
#         assert "Ноутбук" in result
#         assert "89999.99 руб." in result
#         assert "Остаток: 3 шт." in result
#
#     def test_product_repr_method(self):
#         """Тест официального строкового представления товара."""
#         # Arrange
#         product = Product("Смартфон", "Флагман", 59999.99, 10)
#
#         # Act
#         result = repr(product)
#
#         # Assert
#         assert "Product(" in result
#         assert "name='Смартфон'" in result
#         assert "price=59999.99" in result
#         assert "quantity=10" in result
#
#     @pytest.mark.parametrize("price,quantity,expected", [
#         (1000, 10, 10000),
#         (0, 5, 0),
#         (999.99, 3, 2999.97),
#     ])
#     def test_product_price_types(self, price: float, quantity: int, expected: float):
#         """Тест различных типов цен и количеств."""
#         # Act
#         product = Product("Товар", "Описание", price, quantity)
#
#         # Assert
#         assert product.price == price
#         assert product.quantity == quantity
#
#     def test_product_price_setter_positive():
#         product = Product("Test", "Description", 100, 5)
#         product.price = 150
#         assert product.price == 150
#
#     def test_product_price_setter_negative():
#         product = Product("Test", "Description", 100, 5)
#         product.price = -50
#         assert product.price == 100  # цена не изменилась
