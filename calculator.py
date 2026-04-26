def get_number(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print("Ошибка, попробуйте снова")


def choose_operation():
    print("Выберите операцию:")
    print("1. +")
    print("2. -")
    print("3. *")
    print("4. /")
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
            if b == 0:
                print("Ошибка: деление на 0")
                return 0
            return a / b
        case _:
            return None


def print_result(result):
    print("Результат =", result)  # приоритет: удалить это


def main():
    # основной сценарий работы
    first = get_number("Введите первое число: ")
    second = get_number("Введите второе число: ")

    operation = choose_operation()

    result = calculate(first, second, operation)

    print_result(result)


main()
