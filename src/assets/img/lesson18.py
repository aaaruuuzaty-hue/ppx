# # Dictionary (dict, словарь) - тип данных, один из самых часто используемых, который хранит
# # данные в виде пар ключ-значение. Изменяемый.

# # x = {
# #   "ключ": значение,
# #   "ключ": значение,
# #   "ключ": значение,
# # }

# person = {
#     "name": "Oleg",
#     "surname": "Tinkov",
#     "age": 58,
#     "company": "Plata Co.",
# }

# print( person["name"] )
# print( person["age"] )
# # print( person["university"] ) KeyError - обращение к несуществующему ключу

# # Если не хотим получать ошибки при обращении к возможно несуществующему ключу
# # словарь.get(ключ, необяз(стандартное значение)) - позволяет получить значение по ключу, 
# # а если ключа нет, то вернет None(пустоту) 

# print( person.get("university", "ЖАГУ") )

# if person.get("university") is None:
#     print("Тинькоф не окончил универ......")

# # Добавление/изменение/удаление значений
# fruit = {
#     "name": "Kiwi",
#     "price": 180,
#     "currency": "KGS",
#     "color": "Brown"
# }
# print(fruit)

# # словарь["новый_ключ"] = новое_значение
# fruit["country"] = "Madagascar"

# # словарь["существующий_ключ"] = новое_значение
# fruit["price"] = 250

# # Удаление элементов из словаря
# # del словарь["ключ"]
# # словарь.pop("ключ")
# del fruit["color"]
# # fruit.pop("color")

# print(fruit)

# # Особенности ключей
# # Ключ словаря должен быть неизменяемым, примеры: str, int, float, tuple, bool
# # Нельзя использовать: list, dict, set
# valid = {
#     "name": "test",
#     50: "Пятьдесят",
#     1.5: "Полтора",
#     True: "Правда",
#     False: "Ложь",
#     (2, 2): "2 x 2 = 4",
#     (3, 3): "3 x 3 = 9",
#     f"{2 + 2}": "Четыре"
# }

# # print( valid[50] )
# # print( valid[1.5] )
# # print( valid[True] )
# # print( valid[False] )
# # print( valid[(3, 3)] )
# # print( valid["4"] )

# # ============================
# car = {
#     "company": "Toyota",
#     "model": "Camry",
#     "year": 2010,
#     "color": "white",
#     "is_repaired": True
# }

# # словарь.keys() - возвращает ключи словаря
# keys = list(car.keys())
# print( keys )

# # словарь.values() - возвращает значения ключей словаря
# values = list(car.values())
# print( values )

# # словарь.items() - возвращает список из кортежей, где в каждом кортеже
# # первый элемент это ключ, а второй значение
# items = list(car.items())
# # print( items[0][0] )

# print("=" * 50)

# # Словари в циклах
# car = {
#     "company": "Toyota",
#     "model": "Camry",
#     "year": 2010,
#     "color": "white",
#     "is_repaired": True
# }

# for key in car:
#     print(key)

# print("=" * 50)

# for value in car.values():
#     print(value)

# print("=" * 50)

# for key, value in car.items():
#     print(f"{key} -> {value}")