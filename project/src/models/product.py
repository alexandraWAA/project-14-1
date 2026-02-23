from typing import Union
from .base_product import BaseProduct
from .product_mixin import ProductMixin


class Product(ProductMixin, BaseProduct):
    """
    Класс для представления продукта.
    Наследует функциональность от BaseProduct и ProductMixin.
    """

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """
        Инициализация продукта.

        Args:
            name: Название продукта
            description: Описание продукта
            price: Цена продукта
            quantity: Количество в наличии
        """
        # Валидация входных данных
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название продукта должно быть непустой строкой")
        if price <= 0:
            raise ValueError("Цена должна быть положительным числом")
        if quantity < 0:
            raise ValueError("Количество не может быть отрицательным")

        # Вызываем конструктор BaseProduct через миксин
        super().__init__(name, description, price, quantity)

    @property
    def price(self) -> float:
        """Геттер для цены продукта"""
        # Используем price из BaseProduct, а не __price
        return self._BaseProduct__price

    @price.setter
    def price(self, value: float) -> None:
        """
        Сеттер для цены продукта с валидацией.

        Args:
            value: Новая цена
        """
        if value <= 0:
            print("Цена не должна быть меньше или равна нулю")
        elif value < self._BaseProduct__price:
            # Запрашиваем подтверждение при понижении цены
            confirm = input(f"Вы действительно хотите понизить цену с {self._BaseProduct__price} до {value}? (y/n): ")
            if confirm.lower() == 'y':
                self._BaseProduct__price = value
                print("Цена обновлена")
            else:
                print("Цена не изменена")
        else:
            self._BaseProduct__price = value

    def __str__(self) -> str:
        """Строковое представление продукта"""
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: 'Product') -> float:
        """
        Сложение продуктов для получения общей стоимости.

        Args:
            other: Другой продукт

        Returns:
            Общая стоимость двух продуктов
        """
        if not isinstance(other, Product):
            raise TypeError(f"Нельзя сложить Product с {type(other).__name__}")
        return (self.price * self.quantity) + (other.price * other.quantity)

    def is_available(self) -> bool:
        """Проверка наличия продукта"""
        return self.quantity > 0

    @classmethod
    def create_product(cls, name: str, description: str, price: float,
                      quantity: int, **kwargs) -> 'Product':
        """
        Альтернативный конструктор для создания продукта.

        Args:
            name: Название продукта
            description: Описание продукта
            price: Цена продукта
            quantity: Количество в наличии
            **kwargs: Дополнительные параметры для наследников

        Returns:
            Экземпляр Product или его наследника
        """
        return cls(name, description, price, quantity, **kwargs)
