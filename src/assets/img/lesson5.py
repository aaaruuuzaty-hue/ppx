# # Тип данных boolean и операторы сравнения

# # boolean (Булевый тип данных)
# # True(Правда), False(Ложь)
# print(True)
# print(False)

# is_admin = False
# is_parent = False

# # Операторы сравнения: > < == != >= <=
# print( 5 > 2 ) # True
# print( 5 > 10 ) # False
# print( 2 < 8 ) # True
# print( 9 < 3 ) # False 
# print( 5 == 5 ) # True
# print( 10 == 5 ) # False

# print( 5 != 2 ) # True
# print( 0 != 0 ) # False

# print( (5 + 2) > (3 + 2) ) # True
# print( (9 - 9) != 1000 - 999 ) # True

# # >= <= возвращают True либо если оба значения равны
# # либо если одно больше/меньше другого
# print( 5 >= 5 ) # True
# print( 5 >= 2 ) # True
# print( 5 <= 2 ) # False

# # Пример: проверки возраста

# age = int(input("Введите ваш возраст: "))
# print( age >= 18 )

# # Пример: Проверка четности
# # num = 4
# num = int(input("Введите любое число: "))
# #        4 % 2
# print( num % 2 == 0 )


# # Задача №1

# height = int(input("Введите ваш рост: "))
# print(height >= 140)


# # Задача №2

# pass1 = input("Введите пароль: ")
# pass2 = input("Повторите пароль: ")

# print(pass1 == pass2)


# # Задача №3

# length = int(input("Длина: "))
# width = int(input("Ширина: "))

# print(length == width)


# # Задача №4

# temp = float(input("Температура (°C): "))

# print(temp <= 0)


# # Задача №5

# num = int(input("Введите число: "))
# print(num % 5 == 0)


# # Задача №6

# budget = int(input("Ваш бюджет: "))

# print(budget >= 450)


# # Задача №7

# a = int(input("Первое число: "))
# b = int(input("Второе число: "))

# print(a * 3 > b + 10)


# # Типы данных: str, int, float, bool
# # bool(данное) - превращает данное в булевый тип
# # True, False

# # Любое число неравное 0, bool() превратит в True,
# # иначе в False
# # int -> bool
# print( bool(5) )
# print( bool(0) )
# print( bool(-5) )

# # Тоже самое работает с float
# # float -> bool
# print( bool(0.5) )

# # Любую непустую строку bool() превратит в True,
# # иначе в False
# print( bool("adilet") )
# print( bool("") )
# print( bool(" ") )

# # int()
# print( int(True) )  # 1
# print( int(False) ) # 0

# # float()
# print( float(True) )  # 1.0
# print( float(False) ) # 0.0

# # str()
# print( str(True) * 5 )
# print( str(False) * 5 )


# Задача №1

num = int(input("Введите трехзначное число: "))

a = num // 100

c = num % 10

print(a == c)