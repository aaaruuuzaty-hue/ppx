# # list (список) - это тип данных, которых хранит упорядоченную изменяемую
# # коллекцию элементов

# # tuple(кортеж) - тип данных, который хранит упорядоченную 
# # неизменяемую коллекцию элементов
# #           0         1        2
# names = ("Adilet", "Akmat", "Bayel", "Adilet", "Adilet")

# print( names[0] )
# print( names[0:2] )

# print( names.count("Adilet") ) # Считает кол-во повторений элемента
# print( names.index("Akmat") ) # Получает индекс по значению элемента

# # Типы данных: int, str, float, bool, list, tuple

# # Функция tuple() и list()
# word = "orange"
# fruits = ("apple", "banana", "kiwi")

# # Позволяет превратить любой тип данных в список
# print( list(word) )
# # print( list(2) ) ОШИБКА. Можно превратить в список только последовательности
# print( list(fruits) )

# # Аналогичный tuple()
# print( tuple(word) )

# # ===================================

# x = 412090342801024098142
# y = "abc"

# print( x._sizeof_() )
# print( y._sizeof_() )

# # ===================================

# l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# t = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# print( l._sizeof_() )
# print( t._sizeof_() )

# # =================================

# # Примитивные ТД: int, float, bool ,str
# # Объектные ТД: list, tuple

# x = [1, 2, 3]
# y = x

# print(x)
# print(y)


# Задача №1

word = input("Введите слово: ")
word = tuple(word)

max_letter = ""
max_count = 0

for i in word:
    count = word.count(i)
    if count > max_count:
        max_count = count
        max_letter = i
        print(max_letter, max_count)


# Задача №2
immutable_list = ("Анна", "Борис", "Вика", "Анна")
names = input("Введите имя: ").capitalize().strip()

if names in immutable_list:
    print(immutable_list.index(names))
else:
    print(-1)