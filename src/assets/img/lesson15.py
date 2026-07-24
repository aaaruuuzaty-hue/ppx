# # for, ключевое слово continue

# # Типы данных: int, str, float, bool

# # Цикл - это конструкция, которая повторяет один и тот же код определенное код

# count = 1

# while count <= 5:
#     print(count)
#     count += 1

# print("=" * 30)

# # Повторится столько, сколько элементов в последовательности
# # for элемент in последовательность:
# #   код

# # range(начало, конец) - создает последовательность от начала до конца

# # ключевое слово continue(продолжить)

# #        1,2,3,4,5
# for i in range(1, 6):
#     print(i)

# print("=" * 30)

# #        1,2,3,4,5
# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)

# print("=" * 30)

# word = "apple"
# for i in word:
#     print(i * 3)

# # f-строка(шаблонная строка) - это строка в которую можно вставить переменные или python-код
# first_name = "Адилет"
# age = 20
# university = "МНУ"
# favorite_fruit = "апельсины"

# # Меня зовут Адилет. Мне 20 лет. Я учусь в МНУ. Мой любимый фрукт апельсин, он кайф.
# print("Меня зовут", first_name + ". Мне " + str(age) + " лет", "...")

# print(f"Меня зовут {first_name}. Мне {age} лет. Я учусь в {university}. Мой любимый фрукт {favorite_fruit}, он кайф.")


# try:
#     num_1 = int(input("Введите число: "))
#     num_2 = 1
#     for num_2 in range(1, 11):
#         print("Вывод: ", f"{num_1} * {num_2} =", num_1 * num_2)
# except ValueError:
#     print("ТОЛЬКО ЧИСЛА!")


num = int(input("Введите число: "))
sum = 0

for i in range(2, num + 1, 2):
    sum += i

print(f"Вывод: {sum}")
     