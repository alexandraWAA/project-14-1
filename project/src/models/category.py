from project.src.models.product import Product


class Category:
    """
    Класс для описания категории товаров.
    """
    category_count = 0  # Счетчик категорий
    product_count = 0   # Счетчик продуктов

    def __init__(self, name: str, description: str, products=None):
        self.name = name
        self.description = description
        self.__products = products if products else []  # Приватный список продуктов

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product):
        """Метод для добавления продукта в категорию."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self):
        """Геттер для списка продуктов."""
        # Возвращаем строковое представление каждого продукта
        products_str = ""
        for product in self.__products:
            products_str += str(product) + "\n"
        return products_str

    def __str__(self):
        """
        Строковое представление категории.
        Формат: Название категории, количество продуктов: X шт.
        Количество продуктов считается из общего числа всех продуктов на складе.
        """
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def __len__(self):
        """Возвращает количество продуктов в категории."""
        return len(self.__products)

    def __iter__(self):
        """
        Возвращает итератор для перебора товаров категории.
        (Дополнительное задание)
        """
        return CategoryIterator(self.__products)


class CategoryIterator:
    """
    Вспомогательный класс для итерации по товарам категории.
    (Дополнительное задание)
    """
    def __init__(self, products):
        self._products = products
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self._products):
            product = self._products[self._index]
            self._index += 1
            return product
        else:
            raise StopIteration