"""
Скрипт для автоматичного сортування файлів.
Призначення: Рекурсивно читає файли з вихідної папки та копіює їх у 
директорію призначення, групуючи за розширенням файлу.
"""

import os
import shutil
import argparse

def parse_arguments():
    """Парсинг аргументів командного рядка."""
    parser = argparse.ArgumentParser(description="Рекурсивне сортування файлів за розширенням.")
    
    # Перший аргумент: звідки беремо файли
    parser.add_argument("source", help="Шлях до вихідної директорії")
    
    # Другий аргумент: куди копіюємо (необов'язковий, за замовчуванням 'dist')
    parser.add_argument("destination", nargs="?", default="dist", help="Шлях до директорії призначення (дефолт: dist)")
    
    return parser.parse_args()

def recursive_copy(source_dir, dest_dir):
    """Рекурсивно перебирає файли та копіює їх у нові папки за розширенням."""
    try:
        # Перевіряємо кожен об'єкт у папці
        for item in os.listdir(source_dir):
            item_path = os.path.join(source_dir, item)
            
            # Якщо це папка — заходимо всередину (рекурсія)
            if os.path.isdir(item_path):
                recursive_copy(item_path, dest_dir)
            
            # Якщо це файл — копіюємо
            elif os.path.isfile(item_path):
                # Отримуємо розширення файлу (наприклад, '.txt')
                extension = os.path.splitext(item)[1].lower().strip('.')
                
                # Якщо розширення немає, назвемо папку 'no_extension'
                if not extension:
                    extension = "no_extension"
                
                # Створюємо шлях для нової піддиректорії (наприклад, dist/jpg)
                target_folder = os.path.join(dest_dir, extension)
                os.makedirs(target_folder, exist_ok=True)
                
                # Копіюємо файл
                try:
                    shutil.copy2(item_path, target_folder)
                    print(f"Скопійовано: {item} -> {target_folder}")
                except (PermissionError, OSError) as e:
                    print(f"Помилка при копіюванні файлу {item}: {e}")

    except PermissionError:
        print(f"Відмовлено в доступі до директорії: {source_dir}")
    except Exception as e:
        print(f"Сталася помилка: {e}")

def main():
    args = parse_arguments()
    
    # Перевірка чи існує вихідна папка
    if not os.path.exists(args.source):
        print(f"Помилка: Вихідна директорія '{args.source}' не існує.")
        return

    # Запуск процесу
    print(f"Починаємо сортування з '{args.source}' у '{args.destination}'...")
    recursive_copy(args.source, args.destination)
    print("Завершено!")

if __name__ == "__main__":
    main()