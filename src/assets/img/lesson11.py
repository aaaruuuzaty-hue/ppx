# try, except - обработка ошибок в программе

# Синтаксический тип ошибок: Возникает когда мы написали код не по правилам
# языка

# Логический тип ошибок: Возникает когда код с виду правильный, но ошибка
# находится в логике самого кода

# ValueError - неправильное значение в функции
# x = int(input("=> "))
# print( int("adilet") )

# ZeroDivisionError - деление на ноль
# print( 5 / 0 )

# IndexError - индекс вне диапазона
#      01234
# x = "apple"
# print( x[5] )

# TypeError - неправильный тип
# print( "5" + 5 )

# SyntaxError - ошибка синтаксиса
# print(5 +

# Структура ошибки
# Traceback (most recent call last):
#   File "файл в котором ошибка", line номер, in
#  <module>
#     код с ошибкой
#           ~^~
# ТипОшибки: пояснение


# try:
#   код, где может быть ошибка
# except:
#   что делать если ошибка произошла

# try:
#     num = int(input("Введите число: "))
#     print(10 / num)
# except:
#     print("На ноль делить нельзя!")

# try:
#   код, где может быть ошибка
# except ТипОшибки:
#   что делать если ошибка произошла
# except ТипОшибки:
#   что делать если ошибка произошла
# else:
#   выполнится если ошибки НЕ БЫЛО
# finally:
#   выполнится ВСЕГДА

# try:
#     num = int(input("Введите число: "))
#     print(10 / num)
# except ValueError:
#     print("Можно вписать только число")
#     print(10 / 1)
# except ZeroDivisionError:
#     print("Нельзя делить на 0")
#     print(10 / 1)
# else:
#     print("===ПРОГРАММА ВЫПОЛНИЛАСЬ БЕЗ ОШИБОК===")
# finally:
#     print("---КОНЕЦ ПРОГРАММЫ---")

# # ============================

# try:
#     x = int(input("Введите число: "))
#     operator = input("Введите оператор (+, -, *, /): ")
#     y = int(input("Введите число: "))

#     if operator == "+":
#         print(x + y)
#     elif operator == "-":
#         print(x - y)
#     elif operator == "*":
#         print(x * y)
#     elif operator == "/":
#         print(x / y)
#     else:
#         print("Такого оператора нет")
# except ValueError:
#     print("Нельзя писать буквы в поле для чисел")
# except ZeroDivisionError:
#     print("Нельзя делить на 0")
# else:
#     print("Программа выполнена без ошибок")
# finally:
#     print("==============================")


# Задача №1

# try:
#     x = int(input("Введите первое число: "))
#     operator = input("Введите оператор (+, -, *, /, %, **, //):")
#     y = int(input("Введите второе число:"))

#     if operator == "+":
#         result = x + y

#     elif operator == "-":
#         result = x - y

#     elif operator == "*":
#         result = x * y

#     elif operator == "/":
#         result = x / y

#     elif operator == "%":
#         result = x % y

#     elif operator == "**":
#         result = x ** y

#     elif operator == "//":
#         result = x // y
#     else:
#         print("Ошибка: Неверная операция!")

#     print("Результат: ", result)
# except ValueError:
#     print("Нельзя писать буквы в поле для чисел")
# except ZeroDivisionError:
#     print("Нельзя делить на 0")
# else:
#     print("Программа выполнена без ошибок")
# finally:
#     print("Завершено")


# # Задача №2
# try:
#     f = float(input("Введите температуру в Фаренгейтах: "))
#     c = (f - 32) * 5 / 9

#     print("Температура в Цельсиях:", c)
# except ValueError:
#     print("Ошибка: введите числа")
# else:
#     print("Конвертация успешна")


# Задача №3    

try:
    x = int(input("Введите число: "))
    operator = input("Введите оператор (+, -, *, /): ")
    y = int(input("Введите число: "))

    if operator == "+":
        print(x + y)
    elif operator == "-":
        print(x - y)
    elif operator == "*":
        print(x * y)
    elif operator == "/":
        print(x / y)
    else:
        print("Такого оператора нет")
except ValueError:
    print("Нельзя писать буквы в поле для чисел")
except ZeroDivisionError:
    print("Нельзя делить на 0")
else:
    print("Программа выполнена без ошибок")
finally:
    print("==== Конец ====")