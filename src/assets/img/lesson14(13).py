# Циклы while, for

# Типы данных: int, str, float, bool
# Операторы: арифметические, логические, сравнения
# Конструкции: if else elif, переменная

# print(1)
# print(2)
# print(3)
# print(4)
# print(5)
# print(6)
# print(7)
# print(8)
# print(9)
# print(10)

# Что такое цикл?
# Конструкция, которая повторяет один и тот же код определенное кол-во раз
# while - пока

# while условие:
#   код

# word = "o"

# while word != "o" * 50:
#     print(word)
#     word += "o"

# count = 10

# while count >= 1:
#     if count == 5:
#         print("Середина")
#     else:
#         print(count)
#     count -= 1


# num = int(input("Введите число: "))

# while num <= 20:
#     if num % 2:
#         print(num, "Четные числа")
#     else:
#         print(num, "Не четные числа")
#     num += 1

# Бесконечный цикл
# break - ломать - специальная команда чтобы остановить цикл

# count = 1
# while count <= 10:
#     if count == 6:
#         break

#     print(count)
#     count += 1

# while True:
#     x = input("Введите слово: ")

#     if x == "cactus":
#         print("ВЫ УГАДАЛИ!")
#         break
#     else:
#         print("Неправильно, попробуйте ещё раз")



# Задача №1
count = 1
stop_count = int(input("Введите число: "))

while count <= stop_count:
    print(count)
    count += 1

# Задача №2
count = 1
start_count = int(input("Введите число: "))

while count <= start_count:
    print(start_count)
    start_count -= 1

# Задача №3
summa = 0
count = 1
sum_count = int(input("Введите число: "))

while count <= sum_count:
    summa += count
    count += 1

print("Сумма =", summa)

# Задача №4
while True:
    word = input("Введите слово: ")

    if word == "python":
        print("Победа!")
        break
    else:
        print("Попробуй ещё")

# Задача №5
num = int(input("Введите число: "))

while num <= 20 % 2 == 0:
        print(num, "Четные числа")