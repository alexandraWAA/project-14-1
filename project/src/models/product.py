# class Product:
#     name: str
#     description: str
#     __price: float  # приватный атрибут цены
#     quantity: int
#
#     def __init__(self, name, description, price, quantity):
#         self.name = name
#         self.description = description
#         self.__price = price
#         self.quantity = quantity
#
#     @classmethod
#     def new_product(cls, product_data: dict):
#         """Класс-метод для создания продукта из словаря"""
#         return cls(
#             name=product_data['name'],
#             description=product_data['description'],
#             price=product_data['price'],
#             quantity=product_data['quantity']
#         )
#
#     # Дополнительное задание к заданию 3
#     @classmethod
#     def new_product_with_check(cls, product_data: dict, existing_products: list):
#         """С проверкой на дубликаты"""
#         for product in existing_products:
#             if product.name == product_data['name']:
#                 # Товар уже существует
#                 product.quantity += product_data['quantity']
#                 if product_data['price'] > product.price:
#                     product.price = product_data['price']  # используем сеттер
#                 return product
#
#         # Новый товар
#         return cls.new_product(product_data)
#
#     @property
#     def price(self):
#         """Геттер для цены"""
#         return self.__price
#
#     # Базовый сеттер (для основного задания)
#     @price.setter
#     def price(self, new_price):
#         """Сеттер для цены с проверкой"""
#         if new_price <= 0:
#             print("Цена не должна быть нулевая или отрицательная")
#         else:
#             self.__price = new_price
#
#     # Раскомментируйте этот код для дополнительного задания 4
#     """
#     @price.setter
#     def price(self, new_price):
#         # Сеттер с подтверждением понижения цены
#         if new_price <= 0:
#             print("Цена не должна быть нулевая или отрицательная")
#         elif new_price < self.__price:
#             # Понижение цены - запрашиваем подтверждение
#             confirmation = input(f"Понизить цену с {self.__price} до {new_price}? (y/n): ")
#             if confirmation.lower() == 'y':
#                 self.__price = new_price
#                 print("Цена обновлена")
#             else:
#                 print("Операция отменена")
#         else:
#             self.__price = new_price
#     """
#
#
# class Category:
#     name: str
#     description: str
#     __products: list  # приватный атрибут списка товаров
#
#     total_categories = 0
#     total_unique_products = 0
#
#     def __init__(self, name, description, products=None):
#         self.name = name
#         self.description = description
#         self.__products = products if products else []
#         Category.total_categories += 1
#         # При создании категории добавляем количество уникальных продуктов
#         if products:
#             Category.total_unique_products += len(products)
#
#     def add_product(self, product):
#         """Метод для добавления продукта в приватный атрибут products"""
#         self.__products.append(product)
#         Category.total_unique_products += 1
#
#     @property
#     def products(self):
#         """Геттер для получения списка продуктов в нужном формате"""
#         result = ""
#         for product in self.__products:
#             result += f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n"
#         return result.strip()  # убираем последний перенос строки
#
#     def get_products_list(self):
#         """Метод для получения сырого списка продуктов (для внутреннего использования)"""
#         return self.__products
#
#
# # Пример использования
# if __name__ == "__main__":
#     # Создание продуктов
#     product1 = Product("Samsung Galaxy S23", "256GB, Серый цвет, 200MP камера", 180000, 5)
#     product2 = Product("iPhone 15", "512GB, Синий цвет", 210000, 8)
#     product3 = Product("Xiaomi Redmi Note 11", "128GB, Черный цвет", 31000, 14)
#
#     # Создание категории и добавление продуктов
#     category = Category("Смартфоны", "Мобильные телефоны и аксессуары")
#     category.add_product(product1)
#     category.add_product(product2)
#     category.add_product(product3)
#
#     # Вывод информации
#     print("Продукты в категории:")
#     print(category.products)
#
#     print(f"\nВсего категорий: {Category.total_categories}")
#     print(f"Всего уникальных продуктов: {Category.total_unique_products}")
#
#     # Демонстрация работы с ценой
#     print(f"\nТекущая цена iPhone 15: {product2.price}")
#     product2.price = 200000  # Установка новой цены
#     print(f"Новая цена iPhone 15: {product2.price}")
#
#     # Попытка установить некорректную цену
#     product2.price = -100  # Должно вывести сообщение об ошибке
#     print(f"Цена после попытки установки отрицательной цены: {product2.price}")
#
#     # Создание продукта через класс-метод
#     new_product_data = {
#         'name': 'Google Pixel 7',
#         'description': '128GB, Белый цвет',
#         'price': 150000,
#         'quantity': 3
#     }
#     product4 = Product.new_product(new_product_data)
#     category.add_product(product4)
#
#     print(f"\nПосле добавления Google Pixel 7:")
#     # print(category.products)