class Product:
    name: str
    description: str
    __price: float  # приватный атрибут цены
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int):
        self.name = name
        self.description = description
        self.__price = price  # Приватный атрибут цены
        self.quantity = quantity

    @classmethod
    def new_product(cls, product_data: dict):
        """Класс-метод для создания продукта из словаря"""
        return cls(
            name=product_data['name'],
            description=product_data['description'],
            price=product_data['price'],
            quantity=product_data['quantity']
        )

    # Дополнительное задание к заданию 3
    @classmethod
    def new_product_with_check(cls, product_data: dict, existing_products: list):
        """С проверкой на дубликаты"""
        for product in existing_products:
            if product.name == product_data['name']:
                # Товар уже существует
                product.quantity += product_data['quantity']
                if product_data['price'] > product.price:
                    product.price = product_data['price']  # используем сеттер
                return product

        # Новый товар
        return cls.new_product(product_data)

    @property
    def price(self):
        """Геттер для цены"""
        return self.__price

    # Базовый сеттер (для основного задания)
    @price.setter
    def price(self, new_price):
        """Сеттер для цены с проверкой"""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        else:
            self.__price = new_price

    @price.setter
    def price(self, new_price):
        # Сеттер с подтверждением понижения цены
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif new_price < self.__price:
            # Понижение цены - запрашиваем подтверждение
            confirmation = input(f"Понизить цену с {self.__price} до {new_price}? (y/n): ")
            if confirmation.lower() == 'y':
                self.__price = new_price
                print("Цена обновлена")
            else:
                print("Операция отменена")
        else:
            self.__price = new_price

    def __str__(self):
        """
        Строковое представление продукта.
        Формат: Название продукта, X руб. Остаток: X шт.
        """
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other):
        """
        Магический метод сложения продуктов.
        Возвращает сумму произведений цены на количество у двух объектов.
        """
        if type(self) is not type(other):
            raise TypeError("Нельзя складывать товары разных классов")
        return (self.__price * self.quantity) + (other.__price * other.quantity)


class Category:
    """ Класс для описания категории товаров."""
    name: str
    description: str
    __products: list  # приватный атрибут списка товаров
    category_count = 0  # Счетчик категорий
    product_count = 0  # Счетчик продуктов


    def __init__(self, name, description, products=None):
        self.name = name
        self.description = description
        self.__products = products if products else []  # Приватный список продуктов
        Category.category_count += 1
        # При создании категории добавляем количество уникальных продуктов
        if products:
            Category.product_count += len(self.__products)

    def add_product(self, product):
        """Метод для добавления продукта в приватный атрибут products"""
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

    @property
    def products_in_format(self):
        """Геттер для получения списка продуктов в нужном формате"""
        result = ""
        for product in self.__products:
            result += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
        return result.strip()  # убираем последний перенос строки

    def get_products_list(self):
        """Метод для получения сырого списка продуктов (для внутреннего использования)"""
        return self.__products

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


# Пример использования
# Пример использования для проверки
if __name__ == "__main__":
    # Создаем продукты
    product1 = Product("Ноутбук", "Мощный ноутбук для работы", 50000, 10)
    product2 = Product("Мышь", "Беспроводная мышь", 1500, 50)
    product3 = Product("Клавиатура", "Механическая клавиатура", 3000, 30)

    # Проверка __str__ для Product
    print(product1)  # Ноутбук, 50000 руб. Остаток: 10 шт.
    print(product2)  # Мышь, 1500 руб. Остаток: 50 шт.

    # Создаем категорию
    category = Category("Электроника", "Товары для компьютера", [product1, product2])

    # Добавляем продукт
    category.add_product(product3)

    # Проверка __str__ для Category
    print(category)  # Электроника, количество продуктов: 90 шт. (10+50+30)

    # Проверка __add__ для Product
    print(f"Сумма товаров: {product1 + product2}")  # 50000*10 + 1500*50 = 500000 + 75000 = 575000

    # Проверка свойства products (геттер)
    print("\nСписок продуктов в категории:")
    print(category.products)

    # Дополнительное задание: итерация по товарам категории
    print("\nИтерация по товарам категории (доп. задание):")
    for product in category:
        print(product)