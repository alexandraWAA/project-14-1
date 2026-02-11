"""
Модуль с классом Product для представления товара в магазине.
"""


class Product:
    """Класс для представления товара в магазине."""

    def __init__(self, name: str, description: str, price: float, quantity: int):
        """
        Инициализация экземпляра класса Product.

        Args:
            name: Название товара
            description: Описание товара
            price: Цена товара
            quantity: Количество товара в наличии

        Raises:
            ValueError: Если цена или количество отрицательные
        """
        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        if quantity < 0:
            raise ValueError("Количество не может быть отрицательным")

        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def __str__(self) -> str:
        """Строковое представление товара."""
        return f"{self.name}, {self.price:.2f} руб. Остаток: {self.quantity} шт."

    def __repr__(self) -> str:
        """Официальное строковое представление товара."""
        return (f"Product(name='{self.name}', price={self.price}, "
                f"quantity={self.quantity})")