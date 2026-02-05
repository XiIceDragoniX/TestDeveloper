import tkinter as tk
from tkinter import filedialog
import os
# Разделитель ";"
# Формат строки:
# ID - целое положительное число; Название - не пустая строка; Цена - положительное число с плавающей точкой или 0

def main():
    # Скрыть главное окно Tkinter
    root = tk.Tk()
    root.withdraw()

    # Выбор входного файла
    input_file = filedialog.askopenfilename(title="Выберите входной файл с данными", filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")])

    if not input_file:
        print("Файл не выбран. Программа завершена.")
        return

    # Отчёт сохраняется в папку, где находится скрипт
    output_file = os.path.join(os.path.dirname(__file__), "report.txt")

    # Выбор папки для отчёта
    #report_dir = filedialog.askdirectory(title="Выберите папку для сохранения отчёта")
    #if not report_dir:
    #    print("Папка не выбрана. Сохранение отменено.")
    #    return
    #output_file = os.path.join(report_dir, "report.txt")

    total = 0  # сколько всего непустых строк
    valid_count = 0 # сколько строк без ошибок
    errors = [] # список всех ошибок (будет пополняться)

    # Чтение файла
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines() # Читает все строки в список
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return
    # Перебираем строки, начиная с номера 1 (а не 0)
    for line_num, line in enumerate(lines, start=1):
        line = line.strip() # Убираем пробелы и символы перевода строки в начале и в конце.
        if not line:
            continue # Если строка пустая пропускаем её

        total += 1 # Считаем только непустые строки
        parts = line.split(';') # Делим строку на части по символу ";"

        line_errors = []  # Ошибки для текущей строки

        # Проверка количества полей
        if len(parts) != 3: # Если полей не 3 сразу записываем ошибку
            line_errors.append("неверное количество полей (должно быть 3)")
        else: # Если полей 3 проверяем содержимое
            id_str, name, price_str = parts

            # Проверка ID
            if not id_str.isdigit(): # isdigit возвращает true только если строка состоит из цифр
                line_errors.append("ID должен быть целым положительным числом")

            # Проверка названия
            if not name.strip(): # Уберёт пробелы, если результат пустой, то ошибка
                line_errors.append("название товара не может быть пустым")

            # Проверка цены
            try:
                price = float(price_str) # float() может выдать ошибку, ловим её через try/except
                if price < 0: # Если число получилось, но отрицательное тоже ошибка
                    line_errors.append("цена не может быть отрицательной")
            except ValueError:
                line_errors.append("цена должна быть числом")

        # Добавляем все ошибки для этой строки в общий список
        for err in line_errors:
            errors.append(f"Строка {line_num}: {err}")

        # Строка корректна, только если нет ошибок, тогда увеличиваем счетчик
        if not line_errors:
            valid_count += 1

    invalid_count = total - valid_count # Кол-во строк с ошибками

    # Запись отчета.
    # Создается файл report.txt
    # Записывается статистика и список ошибок (если есть)
    # Если не получилось записать выводится ошибка
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(f"Общее количество записей: {total}\n")
            f.write(f"Корректных записей: {valid_count}\n")
            f.write(f"Некорректных записей: {invalid_count}\n\n")

            if errors:
                f.write("Ошибки:\n")
                for err in errors:
                    f.write(f"- {err}\n")
            else:
                f.write("Ошибок не найдено.\n")
        print(f"Отчёт успешно сохранён в: {output_file}")
    except Exception as e:
        print(f"Ошибка при записи отчёта: {e}")

# Данная строка гарантирует, что main() запустится только если файл запущен напрямую, а не импортирован как модуль.
if __name__ == "__main__":
    main()