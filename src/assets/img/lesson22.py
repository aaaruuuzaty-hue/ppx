# # Функция - это именованные блоки кода, которые выполняют определенную задачу.
# # Они позволяют переиспользовать один и тот же код в разных местах.

# # def название_функции():
# #   код

# # # Объявление функции
# # def greet():
# #     print("Привет!!!")

# # # Вызов функции
# # greet()
# # greet()

# # ===============

# def say_hello():
#     print("Приветулечки")

# def say_goodbye():
#     say_hello()
#     print("ПОКУЛЕЧКИ")

# say_hello()

# # ===============

# # Функция может принимать ПАРАМЕТРЫ
# def greet(name):
#     print(f"Привет, {name}")

# # greet(input(">>> "))
# greet("Адилет")
# greet("Байэл")

# # ===============

# def multiplier(a, b, c):
#     print(a * b * c)

# multiplier(5, 3, 4)
# multiplier(1, 5, 2)
# multiplier(3, 2, 2)

# # def format_multiplying_table(a, b):
# #     print(f"{a} x {b} = {a * b}")

# # for i in range(1, 10):
# #     for j in range(1, 10):
# #         format_multiplying_table(i, j)

# # Задача №1
# import time

# def whats_up_message():
#     print("Как у вас дела?")

# whats_up_message()

# def you(answer):

#     print(f"{answer}")
#     time.sleep(1)
#     print(f"Круто!")
    
# you(input(">>> "))


# # Задача №2

# def summary(a, b, c, d, z):
#      print(f"{a} + {b} + {c} + {d} + {z} = {a + b + c + d + z}")

# summary(int(input(">>> ")), int(input(">>> ")), int(input(">>> ")), int(input(">>> ")), int(input(">>> ")))


# Функция - это именованные блоки кода, которые выполняют определенную задачу.
# Они позволяют переиспользовать один и тот же код в разных местах.

# def название_функции():
#   код

# # Объявление функции
# def greet():
#     print("Привет!!!")

# # Вызов функции
# greet()
# greet()

# ===============

def say_hello():
    print("Приветулечки")

def say_goodbye():
    say_hello()
    print("ПОКУЛЕЧКИ")

say_hello()

# ===============

# # Функция может принимать ПАРАМЕТРЫ
# def greet(name):
#     print(f"Привет, {name}")

# # greet(input(">>> "))
# greet("Адилет")
# greet("Байэл")

# ===============

def multiplier(a, b, c):
    print(a * b * c)

multiplier(5, 3, 4)
multiplier(1, 5, 2)
multiplier(3, 2, 2)
# multiplier(int(input(">>>")), int(input(">>>")), int(input(">>>")))

# def format_multiplying_table(a, b):
#     print(f"{a} x {b} = {a * b}")

# for i in range(1, 10):
#     for j in range(1, 10):
#         format_multiplying_table(i, j)

# ===============

# Стандартные значения у параметров
def greet(name = "Гость"):
    print(f"Привет, {name}")

greet("Адилет")

# Именованные аргументы
# Позволяют указывать к какому параметру указать значение
def make_person(name, age, email, workplace = "Безработный"):
    print(f"Имя: {name}")
    print(f"Возраст: {age}")
    print(f"E-mail: {email}")
    print(f"Workplace: {workplace}")

make_person(
    age=55, 
    name="Адилет", 
    email="adikokey@mail.ru"
)

# Возвращаемые значения
import random

def calculate_final_dmg(base_dmg, weapon_dmg):
    dmg = random.randint(base_dmg // 2, base_dmg)
    dmg *= weapon_dmg

    crit_a_chance = random.randint(1, 6)
    crit_b_chance = random.randint(1, 6)

    if crit_a_chance == crit_b_chance:
        dmg *= random.choice([1.1, 1.2, 1.5, 1.8, 2.0])

    return dmg

enemy_hp = 50
final_dmg = calculate_final_dmg(30, 1.5)

print(f"Вы нанесли урон: {final_dmg}")
print(f"HP Противника: {enemy_hp - final_dmg}")

# ===============

def summary(a, b, c):
    result = a + b + c
    return result
    
y = summary(5, 2, 9)
print(y)

# Lambda-функция
# Более короткий способ написать небольшую функцию

# def minus(a, b, c):
#     return a - b - c

# переменная = lambda параметры, ...: код
minus = lambda a, b, c: a - b - c

x = minus(10, 5, 4)
print(x)

# ===============

# Области видимости переменных

# Глобальная переменная
x = 10

def shamon():
    # Функциональная
    print(x)

shamon()
print(x)

# Вложенные функции
def outer():
    print("Я наружняя функция")

    def inner():
        print("Я внутренняя функция")

    inner()

outer()

# Рекурсия
def ask_words(word):
    if word == "стоп":
        return 1

    print(f"Вы сказали слово: {word}")
    x = input(">>> ")

    ask_words(x)

ask_words("Шамон")
