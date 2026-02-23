from .product import Product


class LawnGrass(Product):
    """
    Класс для представления газонной травы.
    Наследуется от Product.
    """

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 country: str, germination_period: str, color: str):
        """
        Инициализация газонной травы.

        Args:
            name: Название травы
            description: Описание травы
            price: Цена травы
            quantity: Количество в наличии
            country: Страна-производитель
            germination_period: Период всхожести
            color: Цвет травы
        """
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color

    def __str__(self) -> str:
        """Строковое представление газонной травы"""
        base_str = super().__str__()
        return f"{base_str} | {self.country}, всходит через {self.germination_period}, {self.color}"

    def __repr__(self) -> str:
        """Подробное представление газонной травы"""
        return (f"LawnGrass(name={self.name}, country={self.country}, "
                f"price={self.price}, color={self.color})")