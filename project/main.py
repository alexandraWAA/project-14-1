""" main.py Модуль для работы с товарами и категориями магазина. """

import json
from typing import List


class Product:
    """Класс для представления товара в магазине."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """
        Инициализация экземпляра класса Product.

        :param name: Название товара
        :param description: Описание товара
        :param price: Цена товара
        :param quantity: Количество товара в наличии
        """
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        """Строковое представление товара."""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."


class Category:
    """Класс для представления категории товаров в магазине."""

    # Атрибуты класса
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: List[Product]):
        """
        Инициализация экземпляра класса Category.

        :param name: Название категории
        :param description: Описание категории
        :param products: Список товаров в категории
        """
        self.name = name
        self.description = description
        self.products = products

        # Обновляем атрибуты класса
        Category.category_count += 1
        Category.product_count += len(products)

    def __str__(self) -> str:
        """Строковое представление категории."""
        return f"{self.name}, количество продуктов: {len(self.products)}"

    def add_product(self, product: Product) -> None:
        """Добавление товара в категорию."""
        self.products.append(product)
        Category.product_count += 1


def load_products_from_json(file_path: str) -> List[Category]:
    """
    Загрузка данных о товарах и категориях из JSON-файла.

    :param file_path: Путь к JSON-файлу
    :return: Список объектов Category
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Файл {file_path} не найден.")
        return []
    except json.JSONDecodeError:
        print(f"Ошибка при чтении JSON-файла {file_path}.")
        return []

    categories = []

    for category_data in data:
        products = []

        for product_data in category_data.get('products', []):
            product = Product(
                name=product_data.get('name', ''),
                description=product_data.get('description', ''),
                price=product_data.get('price', 0.0),
                quantity=product_data.get('quantity', 0)
            )
            products.append(product)

        category = Category(
            name=category_data.get('name', ''),
            description=category_data.get('description', ''),
            products=products
        )
        categories.append(category)

    return categories


if __name__ == "__main__":
    # Пример использования классов
    print("Пример работы с классами:")
    print("-" * 40)

    # Создание товаров
    product1 = Product(
        name="Смартфон",
        description="Мощный смартфон с отличной камерой",
        price=49999.99,
        quantity=10
    )

    product2 = Product(
        name="Ноутбук",
        description="Игровой ноутбук с мощной видеокартой",
        price=89999.99,
        quantity=5
    )

    # Создание категории
    electronics = Category(
        name="Электроника",
        description="Техника и электронные устройства",
        products=[product1, product2]
    )

    print(f"Категория: {electronics}")
    print(f"Количество категорий: {Category.category_count}")
    print(f"Общее количество продуктов: {Category.product_count}")
    print("\nТовары в категории:")
    for product in electronics.products:
        print(f"  - {product}")

    # Пример загрузки из JSON (если файл существует)
    # categories = load_products_from_json('products.json')
    # if categories:
    #     print(f"\nЗагружено категорий из JSON: {len(categories)}")