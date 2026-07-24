# Типы данных: int, str, float, bool

# Логические операторы
# and(и), or(или), not(не)

# True and True -> True
# False and True -> False
# False and False -> False

print(True and True)      # True
#     True and True? True 
print(5 > 2 and 10 < 11)
#     True and False? False
print(10 < 15 and 5 < 2)

# x = int(input('Введите число: '))

# if x >= 10 and x <= 20:
#     print("Число между 10 и 20")
# else:
#     print("Число не в диапазоне")

# ====================================================

# Если температура больше 38 градусов, вывести 
# "Жара! Лучше останься дома"

# Если температура больше 18 градусов и меньше 38, вывести 
# "Приятная погода. Отлично для прогулки"

# Если температура больше 0 градусов и меньше 18, вывести 
# "Прохладно. Советуется надеть легкую куртку"

# Если температура меньше 0 градусов, вывести 
# "Сейчас холодно. Наденьте шапку!"

celcius = int(input("Введите температуру в Цельсиях: "))

if celcius >= 38:
    print("Жара! Лучше останьтесь дома")
elif celcius >= 18 and celcius < 38:
    print("Приятная погода. Отлично для прогулки")
elif celcius >= 0 and celcius < 18:
    print("Прохладно. Советуется надеть легкую куртку")
elif celcius >= -50 and celcius < 0:
    print("Сейчас холодно. Наденьте шапку!")
else:
    print("...")

# ====================================================

# True or True -> True
# True or False -> True
# False or False -> False

#     True or False -> True
print(5 > 2 or 5 < 0)
print( 5 < 10 or (5 > 2 and 5 > 10) )

# Пример:
# В систему может зайти 2 человека, у каждого свои пароли,
# если хотя бы один из паролей правильный, вход в систему
# разрешается

password = input("Введите пароль: ")

if password == "adilet123" or password == "sierra":
    print("Вход разрешен")
else:
    print("Вход запрещен. Неправильный пароль!")

# ====================================================

# Бинарные операторы: 5 * 2, 5 / 5, 5 < 2, and, or
# Унарные операторы: +5, -2, not True

# not переворачивает булевые значения
# not True -> False
# not False -> True

print(not True)
print(not False)

#     not True? False
print(not 5 < 10)
print( not ((not 5 < 10) or (15 < 20 and 20 < 400)) )

# Пример

is_admin = False

if not is_admin:
    print("Вы не админ")
else:
    print("Вы админ")