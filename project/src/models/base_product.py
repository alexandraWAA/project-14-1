from abc import ABC, abstractmethod


class BaseProduct(ABC):
    """
    Абстрактный базовый класс для всех продуктов.
    Определяет обязательные методы и свойства для всех продуктов.
    """

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """
        Инициализация базового продукта.

        Args:
            name: Название продукта
            description: Описание продукта
            price: Цена продукта
            quantity: Количество в наличии
        """
        self.name = name
        self.description = description
        self.__price = price  # Приватный атрибут для цены
        self.quantity = quantity

    @property
    @abstractmethod
    def price(self) -> float:
        """Абстрактный геттер для цены"""
        pass

    @price.setter
    @abstractmethod
    def price(self, value: float) -> None:
        """Абстрактный сеттер для цены с валидацией"""
        pass

    @abstractmethod
    def __str__(self) -> str:
        """Абстрактный метод строкового представления продукта"""
        pass

    @abstractmethod
    def __add__(self, other) -> float:
        """Абстрактный метод для сложения продуктов (общая стоимость)"""
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """Абстрактный метод проверки наличия продукта"""
        pass