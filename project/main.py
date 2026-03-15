#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Модуль с классами для интернет-магазина"""

from typing import List, Optional


class ZeroQuantityError(Exception):
    """Пользовательское исключение для товаров с нулевым количеством"""

    def __init__(self, message="Товар с нулевым количеством не может быть добавлен"):
        self.message = message
        super().__init__(self.message)


class Product:
    """Базовый класс для всех продуктов"""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """Инициализация продукта с проверкой количества"""
        if quantity <= 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

        self.name = name
        self.description = description
        self._price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        """Геттер для цены"""
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        """Сеттер для цены с валидацией"""
        if value <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self._price = value

    def __str__(self) -> str:
        """Строковое представление продукта"""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: 'Product') -> float:
        """Сложение продуктов по стоимости"""
        if type(self) is not type(other):
            raise TypeError("Нельзя складывать товары разных классов")
        return (self.price * self.quantity) + (other.price * other.quantity)


class Smartphone(Product):
    """Класс для смартфонов - наследник Product"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: str,
        model: str,
        memory: int,
        color: str
    ):
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color

    def __str__(self) -> str:
        """Переопределяем строковое представление для смартфона"""
        return (f"{self.name} ({self.model}), {self.price} руб. "
                f"Остаток: {self.quantity} шт. Память: {self.memory}ГБ, Цвет: {self.color}")


class LawnGrass(Product):
    """Класс для газонной травы - наследник Product"""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str
    ):
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def __str__(self) -> str:
        """Переопределяем строковое представление для газонной травы"""
        return (f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт. "
                f"Страна: {self.country}, Цвет: {self.color}")


class Category:
    """Класс для категорий товаров"""

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: List[Product] = None):
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Метод для добавления продукта в категорию с проверкой типа и количества"""
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только продукты или их наследников")

        if product.quantity <= 0:
            raise ZeroQuantityError(f"Товар {product.name} имеет нулевое количество")

        self.__products.append(product)
        Category.product_count += 1
        print(f"Товар {product.name} успешно добавлен в категорию {self.name}")

    def get_average_price(self) -> float:
        """Метод для подсчета среднего ценника всех товаров в категории"""
        try:
            if not self.__products:
                return 0.0

            total_sum = sum(product.price for product in self.__products)
            return round(total_sum / len(self.__products), 2)

        except ZeroDivisionError:
            return 0.0

    @property
    def products(self) -> List[str]:
        """Геттер для списка продуктов - возвращает строковые представления"""
        return [str(product) for product in self.__products]

    def __str__(self) -> str:
        """Строковое представление категории"""
        total_products = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_products} шт."


class Order:
    """Класс для заказов"""

    def __init__(self, products: List[Product] = None):
        self.products = products if products is not None else []

        # Проверяем товары при создании заказа
        for product in self.products:
            if product.quantity <= 0:
                raise ZeroQuantityError(f"Товар {product.name} имеет нулевое количество")

    def add_product(self, product: Product) -> None:
        """Метод для добавления товара в заказ"""
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только продукты")

        if product.quantity <= 0:
            raise ZeroQuantityError(f"Товар {product.name} имеет нулевое количество")

        self.products.append(product)
        print(f"Товар {product.name} добавлен в заказ")

    def total_price(self) -> float:
        """Метод для подсчета общей суммы заказа"""
        return sum(product.price * product.quantity for product in self.products)

    def __str__(self) -> str:
        """Строковое представление заказа"""
        if not self.products:
            return "Заказ пуст"

        products_str = "\n".join(f"  {product}" for product in self.products)
        return f"Заказ:\n{products_str}\nИтого: {self.total_price()} руб."


if __name__ == "__main__":
    print("=== Демонстрация работы программы ===\n")

    # Создание продуктов
    try:
        product1 = Product("Телевизор", "4K телевизор", 50000, 3)
        print(f"Создан: {product1}")
    except ValueError as e:
        print(f"Ошибка: {e}")

    try:
        smartphone = Smartphone(
            "iPhone", "Смартфон Apple", 80000, 5,
            "A15 Bionic", "13 Pro", 256, "черный"
        )
        print(f"Создан: {smartphone}")
    except ValueError as e:
        print(f"Ошибка: {e}")

    # Создание категории
    category = Category("Электроника", "Электронные товары")
    print(f"\nСоздана категория: {category}")