# Dictionary (dict, словарь) - тип данных, один из самых часто используемых, который хранит
# данные в виде пар ключ-значение. Изменяемый.

# x = {
#   "ключ": значение,
#   "ключ": значение,
#   "ключ": значение,
# }

# games = {
#     "name": "Soler",
#     "favorability": "Sun",
#     "profession": "Knight of the sun",
# }

# print(games["name"])
# print(games["profession"])


# person = {
#     "name": "Adilet",
#     "age": 20,
#     "workplace": "IT Run Academy",
#     "is_married": False,
# }

# print(person["name"])
# # print( person["university"] ) KeyError - обращение к несуществующему ключу

# # Если не хотим получать ошибки при обращении к возможно несуществующему ключу
# # словарь.get(ключ, необяз(стандартное значение)) - позволяет получить значение по ключу,
# # а если ключа нет, то вернет None(пустоту)
# print(person.get("university", "ЖАГУ"))

# # Добавление/изменение значений
# fruit = {"name": "Апельсин", "weight": 500, "color": "Оранжевый"}

# print(fruit)

# # словарь["новый_ключ"] = новое_значение
# fruit["country"] = "Africa"

# # словарь["существующий_ключ"] = новое_значение
# fruit["color"] = "Темно-зеленый"

# # Удаление элементов из словаря
# # del словарь["ключ"]
# # словарь.pop("ключ")
# print(fruit.pop("weight"))

# print(fruit)

# # Особенности ключей
# # Ключ словаря должен быть неизменяемым, примеры: str, int, float, tuple, bool
# # Нельзя использовать: list, dict, set
# valid = {
#     "name": "Oleg",
#     50: "Я пятьдесят!",
#     0.5: "Я ноль-пять",
#     True: "Я трушка",
#     (1, 2, 3): "Я кортеж из 3 чисел",
#     (1, 2): "Я кортеж из 2 чисел",
# }

# print(valid["name"])
# print(valid[50])
# print(valid[1 / 2])
# print(valid[True])

# print(valid[(1, 2)])


# # Задача №1

# person = {
#     "name": "Adilet",
#     "age": 20,
#     "workplace": "IT Run Academy",
#     "is_married": False
# }
# while True:
#     key = input("Введите поле: ")

#     if key == "stop":
#         print("STOP!")
#         break

#     print(person.get(key, "Не указано"))

# print("\n", "=====" * 10, "\n")

# # Задача №2

# stock = {"яблоки": 10, "груши": 8, "мандарины": 15, "абрикосы": 12}
# while True:
#     item = input("Товар: ")

#     if item == "стоп":
#         print("СТОП!")
#         break

#     count = int(input("Количество: "))

#     if item not in stock:
#         print("Ошибка! Повторите сначало.")
#         continue

#     if item in stock:
#         stock[item] = stock.get(item, 0) + count
#         print(stock)


# print("\n", "=====" * 10, "\n")

# # Задача №3

# stock = {"яблоки": 5, "груши": 8}
# item = input("Удалить товар: ")

# if item in stock:
#    del stock[item] 
# else:
#     print(stock.get(item, "Нет в наличии"))
# print(stock)

# print("\n", "=====" * 10, "\n")

# # Задача №4

# locations = {
#     (1, 1): "Библиотека",
#     (2, 3): "Парк",
#     (4, 0): "Стадион"
# }
# x = int(input("X: "))
# y = int(input("Y: "))
# print(locations.get((x, y)))

# print("\n", "=====" * 10, "\n")

# # Задача №5

# settings = {"theme": "light", "lang": "ru", "font": 14}
# key = input("Ключ: ")
# val = input("Значение: ")
# settings[key] = val

# print(settings)

# print("\n", "=====" * 10, "\n")

# # Задача №6

# scores = {}
# while True:
#     name = input("Игрок (или 'стоп'): ")
#     if name == "стоп" or name == "stop":
#         break
#     pts = int(input("Очки: "))
#     if name in scores:
#         scores[name] += pts
#     else:
#         scores[name] = pts

# print(scores)

# print("\n", "=====" * 10, "\n")

# Задача №7
