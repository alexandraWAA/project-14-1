from typing import List, Iterator
from .product import Product


class Category:
    """
    Класс для представления категории продуктов.
    """

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: List[Product] = None):
        """
        Инициализация категории.

        Args:
            name: Название категории
            description: Описание категории
            products: Список продуктов в категории
        """
        self.name = name
        self.description = description
        self.__products = []

        if products:
            for product in products:
                self.add_product(product)

        Category.category_count += 1

    def add_product(self, product: Product) -> None:
        """
        Добавление продукта в категорию.

        Args:
            product: Продукт для добавления
        """
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только продукты")

        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> List[str]:
        """
        Геттер для списка продуктов в строковом представлении.

        Returns:
            Список строковых представлений продуктов
        """
        return [str(product) for product in self.__products]

    def get_products_info(self) -> List[dict]:
        """
        Получение детальной информации о продуктах.

        Returns:
            Список словарей с информацией о продуктах
        """
        return [
            {
                'name': product.name,
                'description': product.description,
                'price': product.price,
                'quantity': product.quantity
            }
            for product in self.__products
        ]

    def __str__(self) -> str:
        """Строковое представление категории"""
        total_products = len(self.__products)
        return f"{self.name}, количество продуктов: {total_products} шт."

    def __iter__(self) -> Iterator[Product]:
        """
        Итератор для перебора продуктов в категории.
        """
        return iter(self.__products)
