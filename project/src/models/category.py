# """
# Модуль с классом Category для представления категории товаров.
# """
#
# from typing import List
# from .product import Product
#
#
# class Category:
#     """Класс для представления категории товаров в магазине."""
#
#     # Атрибуты класса
#     category_count: int = 0
#     product_count: int = 0
#     name: str
#     description: str
#     __products: list  # приватный атрибут
#
#     total_categories = 0
#     total_unique_products = 0
#
#     @property
#     def products(self):
#         """Геттер для получения списка продуктов в нужном формате"""
#         result = ""
#         for product in self.__products:
#             result += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
#         return result
#
#     def add_product(self, product):
#         """Метод для добавления продукта в приватный атрибут products"""
#         self.__products.append(product)
#         Category.total_unique_products += 1
#
#     def __init__(self, name: str, description: str, products: List[Product]):
#         """
#         Инициализация экземпляра класса Category.
#
#         Args:
#             name: Название категории
#             description: Описание категории
#             products: Список товаров в категории
#
#         Raises:
#             ValueError: Если products не является списком объектов Product
#         """
#         if not isinstance(products, list):
#             raise TypeError("products должен быть списком")
#
#         self.name = name
#         self.description = description
#         self.products = products
#
#         # Обновляем атрибуты класса
#         Category.category_count += 1
#         Category.product_count += len(products)
#
#     def __str__(self) -> str:
#         """Строковое представление категории."""
#         return f"{self.name}, количество продуктов: {len(self.products)}"
#
#     def __repr__(self) -> str:
#         """Официальное строковое представление категории."""
#         return (f"Category(name='{self.name}', "
#                 f"product_count={len(self.products)})")
#
#     def add_product(self, product: Product) -> None:
#         """
#         Добавление товара в категорию.
#
#         Args:
#             product: Объект Product для добавления
#
#         Raises:
#             TypeError: Если передан не объект Product
#         """
#         if not isinstance(product, Product):
#             raise TypeError("Можно добавить только объект Product")
#
#         self.products.append(product)
#         Category.product_count += 1
#
#     def get_total_value(self) -> float:
#         """
#         Расчет общей стоимости всех товаров в категории.
#
#         Returns:
#             Общая стоимость товаров в категории
#         """
#         return sum(product.price * product.quantity for product in self.products)