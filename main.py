"""Программа для создания и обработки двумерных массивов."""

import numpy as np


def input_dimensions(state):
    """Ввод размера массива."""
    try:
        rows = int(input("Введите кол-во строк массива: ").strip())
        cols = int(input("Введите кол-во столбцов массива: ").strip())
        if rows <= 0 or cols <= 0:
            print("Ошибка: размеры массива должны быть положительными")
            return
        state["rows"] = rows
        state["cols"] = cols
        state["array"] = None
        print(f"Размер массива: {rows} строк на {cols} столбцов")
    except ValueError:
        print("Ошибка: введите целое число")


def create_manually(rows, cols):
    """Ручной ввод."""
    arr = np.zeros((rows, cols), dtype=int)

    print(f"\nЗаполнение массива {rows} на {cols} вручную:")

    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    value = int(input(f"Введите элемент [{i}][{j}]: "))
                    arr[i, j] = value
                    break
                except ValueError:
                    print("Ошибка: введите целое число")
                except OverflowError:
                    print("Ошибка: слишком большое число")

    return arr


def create_auto(rows, cols):
    """Автоматическое заполнение."""
    return np.random.randint(0, 101, size=(rows, cols))


def create_array_menu(state):
    """Меню создания массива."""
    if state["rows"] <= 0 or state["cols"] <= 0:
        print("Перед заполнением задайте размеры массива")
        return

    while True:
        print("\nЗаполнение массива")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите действие (1-3): ").strip()

        if choice == "1":
            state["array"] = create_manually(state["rows"], state["cols"])
            print("Массив успешно заполнен вручную")
            break
        if choice == "2":
            state["array"] = create_auto(state["rows"], state["cols"])
            print("Массив успешно заполнен автоматически")
            break
        if choice == "3":
            break
        print("Ошибка: выберите действие от 1 до 3")


def view_array(state):
    """Просмотр массива."""
    if state["array"] is None:
        print("Перед просмотром создайте массив")
    else:
        print("\nТекущий массив:")
        print(state["array"])


def task_one(arr):
    """Вывод индексов отрицательных элементов."""
    indices = np.argwhere(arr < 0)
    if indices.size == 0:
        print("Отрицательные элементы отсутствуют")
        return
    print("Индексы отрицательных элементов:")
    for i, j in indices:
        print(f"Строка {i}, столбец {j} (индекс: [{i}][{j}])")


def task_two(arr):
    """Вывод элементов, кратных 5, и их индексов."""
    indices = np.argwhere(arr % 5 == 0)
    if indices.size == 0:
        print("Элементы, кратные 5, отсутствуют")
        return
    print("Элементы, кратные 5, и их индексы:")
    for i, j in indices:
        print(f"Элемент: {arr[i, j]}, индекс: [{i}][{j}]")


def task_three(arr):
    """Подсчёт положительных элементов выше главной диагонали."""
    rows, cols = arr.shape
    count = sum(
        1 for i in range(rows)
        for j in range(i + 1, cols) if arr[i, j] > 0
    )
    print(
        "Количество положительных элементов массива, "
        f"расположенных выше главной диагонали: {count}"
    )


def task_four(arr):
    """Обмен первого и последнего столбцов."""
    rows, cols = arr.shape

    if cols < 2:
        print("Ошибка: в массиве меньше двух столбцов")
        return

    for i in range(rows):
        arr[i, 0], arr[i, cols - 1] = arr[i, cols - 1], arr[i, 0]

    print("Первый и последний столбцы поменялись местами.")
    print(arr)


def task_five(arr):
    """Сумма положительных элементов в строках без нулей."""
    arr_no_zeros = [row for row in arr if not np.any(row == 0)]
    total = sum(int(np.sum(row[row > 0])) for row in arr_no_zeros)
    print(f"Сумма положительных элементов в строках без 0 внутри: {total}")


def functions(state):
    """Меню выполнения функций."""
    if state["array"] is None:
        print("\nПеред началом работы создайте массив")
        return

    actions = {
        "а": task_one,
        "б": task_two,
        "в": task_three,
        "г": task_four,
        "д": task_five,
    }

    while True:
        print("\nВыполнение функций:")
        print("а) Напечатать индексы отрицательных элементов массива")
        print("б) Вывести на экран элементы массива, кратные 5, и их индексы")
        print("в) Найти количество положительных элементов выше главной диагонали")
        print("г) Поменять местами первый и последний столбец")
        print("д) Вычислить сумму положительных элементов в строках без нулей")
        print("н) Назад")
        choice = input("Выберите пункт: ").strip().lower()

        if choice in ("н", "назад"):
            break
        action = actions.get(choice)
        if action:
            print()
            action(state["array"])
        else:
            print("Ошибка: выберите русскую букву от а до д или н (назад)")


def main():
    """Главное меню."""
    state = {"rows": 0, "cols": 0, "array": None}
    menu_actions = {
        "1": lambda: input_dimensions(state),
        "2": lambda: create_array_menu(state),
        "3": lambda: view_array(state),
        "4": lambda: functions(state),
    }

    while True:
        print("\nГЛАВНОЕ МЕНЮ:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр созданного массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input("Выберите пункт меню (1-5): ").strip()

        if choice == "5":
            print("Выход из программы")
            break
        action = menu_actions.get(choice)
        if action:
            action()
        else:
            print("Ошибка: выберите пункт от 1 до 5.")


if __name__ == "__main__":
    main()
