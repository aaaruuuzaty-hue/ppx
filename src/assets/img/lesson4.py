# Типы данных: int, str, float
# Функции: print(), input(), int(), str(), float()

print(500) # int
print("adilet") # str
print(0.5) # float

# Преобразование типов данных
# По сути превращение одного типа данных в другой
# int(данное) - превращает данное в число(integer)
# str(данное) - превращает данное в строку(string)
# float(данное) - превращает данное в float

# Когда используешь int() и ложишь туда float
# то числа после точки просто убираются.
# float -> int

print(int(1.5))
print(int(2.00021439))

# print(int(Adilet)) - ошибка.
# Не может превратить буквы и спец. символы в числа
# str -> int
print(int("12"))

# print( int("0.5") ) ошибка так как . спец символ

# Функция type() - позволяет узнать тип данных
print( type(2) )
print( type("adilet") )
print( type(0.5) )
# 500 -> "500" -> <class 'str'>
print( type( str(500) ) )

# str() превращает ВСЕ в строку
print( str(0.5) * 10 )

# float() превращает даныне в float
# "20" -> 20 -> 20.0
print( float("20") )
# "0.5005" -> 0.5005
print( float("0.5005") )


print( float() ) # 0.0
print( int() ) # 0
print( str() ) # ""

# Пример с str()

km = int(input("Введите километры: "))
m = int(input("Введите метры: "))

sm1 = km * 100000
sm2 = m * 10000

result = sm1 + sm2

# Оказывается это N сантиметров
print("Оказывается это " + str(result) + " сантиметров")


# Задача №1

text = input("Введите число: ")
result = int(text) + 10

print(str(result))


# Задача №2

fractional_num = float(input("Введите нецелое число: "))
result = int(fractional_num)
print(result)


# Задача №3

text_num1 = input("Первое число: ")
text_num2 = input("Второе число: ")
number = int(text_num1 + text_num2)
result = str(number)

print("Сумма: ", result)


# Задача №4

data = input("Введите данные: ")
Original_value = data