# Условия в Python
# Конструкция if else elif

# if - если
# else - иначе

# Если условие = True, то код сработает
# если условие = False, то либо выполнится код внутри else
# либо если else нет, то код просто не сработает
# if условие:
#     код
# else:
#   код

# age = 20

# if age >= 18:
#     print("Вы совершеннолетний")
# else:
#     print("Вы несовершеннолетний!!!")

# # ============
# number = int(input("Введите число: "))

# if number % 2 == 0:
#     print("Это четное число!")
# else:
#     print("Это нечетное число...")


# # Задача №1
# num = int(input("Введите число: "))

# if num >= 18:
#     print("Доступ разрешён")
# else:
#     print("Доступ запрещён")


# # Задача №2
# password = input("Введите пароль: ")

# if password == "CoNoR":
#     print("Добро пожаловать!")
# else:
#     print("Доступ запрещён")


# # Задача №3
# x = int(input("Введите число: "))

# if x > 0:
#     print("Положительное")
# elif x == 0:
#     print("Неитральное")
# else:
#     print("Отрицательное")


# # Задача №4
# a = int(input("Первое число: "))
# b = int(input("Второе число: "))

# if a == b:
#     print("Совпадают")
# else:
#     print("Разные")


# # elif сработает если не сработал if до него либо elif который до него
# x = "adilet"

# # "adilet" == "orange"? False
# if x == "orange":
#     print("x это апельсин")
# # "adilet" == "apple"? False
# elif x == "apple":
#     print("x это яблоко")
# # "adilet" == "pear"? False
# elif x == "pear":
#     print("x это pear")
# else:
#     print("x это что-то")

# # Проверка на положительность числа
# x = int(input("Введите число: "))

# if x > 0:
#     print("Число положительное")
# elif x == 0:
#     print("Число нейтральное")
# else:
#     print("Число отрицательное")


# Задача №1
a = int(input("Первое число: "))
b = int(input("Второе число: "))

if a > b:
    print("Первое больше")
elif a == b:
    print("Числа равны")
else:
    print("Первое меньше")


# Задача №2
grade = int(input("Введите бал: "))

if grade <= 39:
    print("Неудовлетворительно")
elif grade <= 59:
    print("Удовлетворительно")
elif grade <= 89:
    print("Хорошо")
else:
    print("Отлично")


# Задача №3
traffic_light = input("Какой цвет: ")

if traffic_light == "красный":
    print("Стой")
elif traffic_light == "желтый":
    print("Приготовься")
elif traffic_light == "зеленый":
    print("Иди")
else:
    print("Неизвестный цвет")


# Задача №4
week = int(input("Какой сегодня день недели: "))

if week == 1:
    print("Понедельник")
elif week == 2:
    print("Вторник")
elif week == 3:
    print("Среда")
elif week == 4:
    print("Четверг")
elif week == 5:
    print("Пятница")
elif week == 6:
    print("Суббота")
elif week == 7:
    print("Воскресенье")
else:
    print("Ошибка")