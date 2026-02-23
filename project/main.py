"""
Основной файл для запуска и демонстрации работы магазина.
"""

from project.src.models import Product
from project.src.models import Smartphone
from project.src.models import LawnGrass
from project.src.models import Category


def main():
    """
    Демонстрация работы всех классов.
    """
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ МАГАЗИНА")
    print("=" * 50)

    # Создание категорий
    electronics = Category("Электроника", "Электронные товары")
    garden = Category("Сад и огород", "Товары для сада")

    print(f"\nСозданы категории: {electronics.name}, {garden.name}")

    # Создание продуктов
    print("\n--- Создание продуктов ---")
    phone = Product("iPhone 14", "Флагманский смартфон Apple", 90000, 5)
    laptop = Product("MacBook Pro", "Профессиональный ноутбук", 150000, 3)

    # Создание специализированных продуктов
    samsung = Smartphone(
        "Samsung S23", "Флагманский смартфон Samsung", 80000, 7,
        3.36, "S23 Ultra", 512, "Фиолетовый"
    )

    grass = LawnGrass(
        "Газон спортивный", "Для футбольных полей", 2500, 30,
        "Голландия", "10-12 дней", "Изумрудный"
    )

    # Добавление продуктов в категории
    print("\n--- Добавление продуктов в категории ---")
    electronics.add_product(phone)
    electronics.add_product(laptop)
    electronics.add_product(samsung)
    garden.add_product(grass)

    print(f"В категории '{electronics.name}': {len(electronics.products)} товаров")
    print(f"В категории '{garden.name}': {len(garden.products)} товаров")

    # Вывод информации о продуктах
    print("\n--- Информация о продуктах ---")
    for product_str in electronics.products:
        print(f"  {product_str}")

    for product_str in garden.products:
        print(f"  {product_str}")

    # Демонстрация работы с ценой
    print("\n--- Работа с ценой ---")
    print(f"Текущая цена iPhone: {phone.price} руб.")

    # Попытка установить некорректную цену
    print("\nПопытка установить отрицательную цену:")
    phone.price = -1000

    # Проверка наличия
    print("\n--- Проверка наличия ---")
    print(f"iPhone в наличии: {phone.is_available()}")
    print(f"Ноутбук в наличии: {laptop.is_available()}")

    # Демонстрация сложения продуктов
    print("\n--- Стоимость всех товаров ---")
    total_cost = phone + laptop
    print(f"Общая стоимость iPhone и MacBook: {total_cost} руб.")

    # Вывод статистики
    print("\n--- Статистика ---")
    print(f"Всего категорий: {Category.category_count}")
    print(f"Всего продуктов: {Category.product_count}")

    print("\n" + "=" * 50)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
    print("=" * 50)


if __name__ == "__main__":
    main()