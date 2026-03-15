import os


def print_directory_structure(start_path, indent=""):
    """Рекурсивно выводит структуру директории."""
    try:
        items = os.listdir(start_path)
    except PermissionError:
        return

    for item in items:
        # Пропускаем скрытые папки и виртуальное окружение
        if item.startswith('.') or item == '__pycache__' or item == '.venv':
            continue

        item_path = os.path.join(start_path, item)
        print(f"{indent}├── {item}")

        if os.path.isdir(item_path):
            print_directory_structure(item_path, indent + "│   ")


# Получаем текущую директорию
current_dir = os.getcwd()
print(f"Структура проекта в: {current_dir}")
print("=" * 50)
print_directory_structure(current_dir)
print("=" * 50)

# Ищем конкретные файлы
print("\nПоиск файлов product.py и category.py:")
print("=" * 50)

found_files = []
for root, dirs, files in os.walk(current_dir):
    # Пропускаем виртуальное окружение
    if '.venv' in root or '__pycache__' in root:
        continue

    for file in files:
        if file in ['product.py', 'category.py']:
            full_path = os.path.join(root, file)
            found_files.append(full_path)
            print(f"Найден: {full_path}")

if not found_files:
    print("Файлы не найдены!")

print("=" * 50)