def get_number(prompt):
    value = input(prompt)
    return int(value)


def choose_operation():
    print("Выберите операцию:")
    print("1. Сложение (+)")
    print("2. Вычитание (-)")
    print("3. Умножение (*)")
    print("4. Деление (/)")
    return int(input("Операция: "))


def calculate(a, b, op):
    match op:
        case 1:
            return a + b
        case 2:
            return a - b
        case 3:
            return a * b
        case 4:
            return a / b
        case _:
            return None


def print_result(result):
    print(">>> RESULT:", result)  # приоритет: сохранить данный вывод


def main():
    print("Добро пожаловать в калькулятор!")

    first = get_number("Введите первое число: ")
    second = get_number("Введите второе число: ")

    operation = choose_operation()

    result = calculate(first, second, operation)

    print_result(result)

    print("Спасибо за использование калькулятора!")


main()
