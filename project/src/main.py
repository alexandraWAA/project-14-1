#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""Модуль с классами для интернет-магазина"""

from typing import List, Union


class Product:
    """Базовый класс для всех продуктов"""

    def __init__(self, name: str, description: str, price: float, quantity: int):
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
        """Метод для добавления продукта в категорию с проверкой типа"""
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только продукты или их наследников")
        self.__products.append(product)
        Category.product_count += 1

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

    def __init__(self, products: List[Product]):
        self.products = products

    def total_price(self) -> float:
        """Метод для подсчета общей суммы заказа"""
        return sum(product.price * product.quantity for product in self.products)

    def __str__(self) -> str:
        """Строковое представление заказа"""
        products_str = "\n".join(f"  {product}" for product in self.products)
        return f"Заказ:\n{products_str}\nИтого: {self.total_price()} руб."


# Пример использования
if __name__ == "__main__":
    # Создаем продукты
    product1 = Product("Телевизор", "4K телевизор", 50000, 3)
    smartphone1 = Smartphone("iPhone", "Смартфон Apple", 80000, 5,
                             "A15 Bionic", "13 Pro", 256, "черный")
    grass1 = LawnGrass("Газон", "Быстрорастущая трава", 1500, 10,
                       "Россия", "7-10 дней", "зеленый")

    # Создаем категории
    electronics = Category("Электроника", "Электронные товары")
    electronics.add_product(product1)
    electronics.add_product(smartphone1)

    garden = Category("Сад", "Товары для сада")
    garden.add_product(grass1)

    # Выводим информацию
    print(electronics)
    print(garden)

    print("\nТовары в категории Электроника:")
    for product in electronics.products:
        print(f"  {product}")

    print("\nТовары в категории Сад:")
    for product in garden.products:
        print(f"  {product}")

    # Проверка сложения
    try:
        total = smartphone1 + grass1  # Должна возникнуть ошибка
    except TypeError as e:
        print(f"\nОшибка при сложении разных классов: {e}")

    # Корректное сложение
    smartphone2 = Smartphone("Samsung", "Флагман Samsung", 70000, 3,
                             "Snapdragon 8", "S23", 512, "белый")
    total_smartphones = smartphone1 + smartphone2
    print(f"\nОбщая стоимость смартфонов: {total_smartphones} руб.")

    # Создаем заказ
    order = Order([smartphone1, grass1])
    print(f"\n{order}")