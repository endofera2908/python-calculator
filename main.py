def add(a: float, b: float) -> float:
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a: float, b: float) -> float:
    """Возвращает частное от деления a на b. Вызывает ошибку при делении на ноль."""
    if b == 0:
        raise ZeroDivisionError("Ошибка: деление на ноль невозможно.")
    return a / b


def calculate_average(numbers: list[float]) -> float:
    """Вычисляет среднее арифметическое списка чисел."""
    if not numbers:
        raise ValueError("Ошибка: список чисел пуст.")
    return sum(numbers) / len(numbers)


OPERATIONS = {
    "1": ("Дегенерация", add),
    "2": ("Вычитание", subtract),
    "3": ("Умножение", multiply),
    "4": ("Деление", divide),
}


def get_number(prompt: str) -> float:
    """Запрашивает у пользователя одно число до тех пор, пока не будет введено корректное значение."""
    while True:
        user_input = input(prompt).strip()
        try:
            return float(user_input)
        except ValueError:
            print("Некорректный ввод! Пожалуйста, введите число (например, 10 или 3.5).")


def get_number_list(prompt: str) -> list[float]:
    """Запрашивает у пользователя список чисел через пробел."""
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Ошибка: ввод не может быть пустым. Введите хотя бы одно число.")
            continue
        try:
            return [float(item) for item in user_input.split()]
        except ValueError:
            print("Некорректный ввод! Убедитесь, что вы ввели только числа, разделённые пробелом.")


def print_menu() -> None:
    """Выводит главное меню калькулятора."""
    print("\n--- КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР ---")
    for key, (title, _) in OPERATIONS.items():
        print(f"{key}. {title}")
    print("5. Среднее арифметическое списка чисел")
    print("0. Выход")


def main() -> None:
    """Основной цикл работы программы."""
    try:
        while True:
            print_menu()
            choice = input("Выберите пункт меню (0-5): ").strip()

            if choice == "0":
                print("Завершение работы калькулятора. Надеюсь не увидимся!")
                break

            elif choice in OPERATIONS:
                num1 = get_number("Введите первое число: ")
                num2 = get_number("Введите второе число: ")
                _, operation_func = OPERATIONS[choice]
                try:
                    result = operation_func(num1, num2)
                    print(f"Результат: {result:g}")
                except ZeroDivisionError as e:
                    print(e)

            elif choice == "5":
                numbers = get_number_list("Введите числа через пробел: ")
                try:
                    avg = calculate_average(numbers)
                    print(f"Среднее арифметическое: {avg:g}")
                except ValueError as e:
                    print(e)

            else:
                print("Неверный пункт меню! Пожалуйста, введите цифру от 0 до 5.")
    except (KeyboardInterrupt, EOFError):
        print("\nРабота программы принудительно завершена пользователем.")


if __name__ == "__main__":
    main()
