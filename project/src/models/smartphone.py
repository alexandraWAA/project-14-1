from .product import Product


class Smartphone(Product):
    """
    Класс для представления смартфона.
    Наследуется от Product.
    """

    def __init__(self, name: str, description: str, price: float, quantity: int,
                 performance: float, model: str, memory: int, color: str):
        """
        Инициализация смартфона.

        Args:
            name: Название смартфона
            description: Описание смартфона
            price: Цена смартфона
            quantity: Количество в наличии
            performance: Производительность (в GHz)
            model: Модель смартфона
            memory: Объем памяти (в GB)
            color: Цвет смартфона
        """
        super().__init__(name, description, price, quantity)
        self.performance = performance
        self.model = model
        self.memory = memory
        self.color = color

    def __str__(self) -> str:
        """Строковое представление смартфона"""
        base_str = super().__str__()
        return f"{base_str} | {self.model}, {self.performance}GHz, {self.memory}GB, {self.color}"

    def __repr__(self) -> str:
        """Подробное представление смартфона"""
        return (f"Smartphone(name={self.name}, model={self.model}, "
                f"price={self.price}, memory={self.memory}GB)")