def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero')
    return a / b


if __name__ == '__main__':
    operations = {'+': add, '-': subtract, '*': multiply, '/': divide}
    try:
        a = float(input('Первое число: '))
        op = input('Операция (+, -, *, /): ')
        b = float(input('Второе число: '))
        print('Результат:', operations[op](a, b))
    except (ValueError, KeyError) as error:
        print('Ошибка:', error)
