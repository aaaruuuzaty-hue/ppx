# # Типы данных: int, str, float, bool

# # list (список) - это тип данных, которых хранит упорядоченную изменяемую
# # коллекцию элементов

# # Тупой способ
# # student1 = "Adilet"
# # student2 = "Bilolidin"
# # student3 = "Ermart"
# # student4 = "Ayub"
# # student5 = "Roma"

# # Способ со списками
# # Списки создаются с помощью [элемент1, элемент2]
# #              0           1          2        3        4
# students = ["Adilet", "Bilolidin", "Ermart", "Ayub", "Roma"]

# print( students[2] )
# print( len(students) )

# print("=" * 30)

# for i in students:
#     print(i)

# print("=" * 30)

# #       0  1  2  3  4
# nums = [1, 2, 3, 4, 5]

# print(nums[0] + nums[3])

# for i in nums:
#     if i % 2 == 0:
#         print(i)

# ============

# список.append(элемент) - добавляет новый элемент в конец списка
# fruits = ["apple", "banana"]

# print(fruits)

# x = input("Надо ли добавлять апельсины?").lower().strip()

# if "да" in x:
#     fruits.append("orange")

# print(fruits)

# ============

# fruits = ["apple", "banana"]
# print(fruits)
# fruits.append("orange")
# print(fruits)

# ============

# список.pop(индекс) - удаляет элемент по индексу
# список.remove(значение) - удаляет элемент по значению
#              0        1         2
# students = ["Akmat", "Bayel", "Adilet"]
# print(students)

# students.pop(2) # IndexError если к несуществующему индексу обратиться
# students.remove("Akmat") # ValueError если к несуществующему элементу
# print(students)

# ============

# список.insert(индекс, элемент) - вставляет по указанному индексу элемент
#            0        1          2
# fruits = ["apple", "banana", "orange"]
# print(fruits)

# fruits.insert(1, "pear")
# fruits.insert(2, "kiwi")
# print(fruits)

# ============

# список.extend(список2) - расширяет список1 списком2
# nums = [1, 2, 3]
# nums2 = [4, 5, 6]
# nums3 = [7, 8, 9]

# nums.extend(nums2)
# nums += nums2
# result = nums + nums2 + nums3

# print(result)

# ============

# список.clear() - очистить список
# x = [1, 2]
# x.clear()
# print(x)

# ============

# список.sort(reverse=булеан(необяз)) - сортировка

# numbers = [5, 2, 8, 1, 3]
# # numbers = ["b", "a", "c", "t"]
# # numbers = [0.2, 0.00099, 0.430, 1.2]
# # numbers = [True, False, False, True]
# print(numbers)

# numbers.sort()
# print(numbers)

# ============
#              0           1         2
# veggies = ["cucumber", "carrot", "potato"]

# print( veggies[0:2] )

# ============
# names = ["Adilet", "Akmat", "Bayel"]
# x = input("Введите ваше имя: ")

# if x in names:
#     print("ВЫ ОСОБО ОПАСНЫЙ ПРЕСТУПНИК. ВЫ АРЕСТОВАНЫ И ИМЕЕТЕ ПРАВО ХРАНИТЬ МОЛЧАНИЕ!!!")
# else:
#     print("Можете идти...")

# ============
# max(список) - находит максимальное число в списке
# min(список) - находит минимальное число в списке
# sum(список) - находит сумму чисел в списке
# nums = [4, 20, 15, 99]

# print( max(nums) )
# print( min(nums) )
# print( sum(nums) )

# Задача №1
products = []
x = input("Введите список продктов: ").capitalize()
x = x.capitalize()
while x != "Стоп":
        products.append(x)
        x = input("Введите список продктов: ").capitalize()
print(products)
for i in products:
        print(i)

# Задача №2
guest_list = []