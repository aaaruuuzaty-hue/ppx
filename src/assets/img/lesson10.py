# x = int(input("Введите первое число: "))
# operator = input("Введите оператор (+, -, *, /, %):")
# y = int(input("Введите второе число:"))

# if operator == "+":
#     result = x + y

# elif operator == "-":
#     result = x - y

# elif operator == "*":
#     result = x * y

# elif operator == "/":
#     if y != 0:
#         result = x / y
#     else:
#         print("На 0 делить нельзя!")

# elif operator == "%":
#     result = x % y

# elif operator == "**":
#     result = x ** y

# elif operator == "//":
#     result = x // y
# else:
#     print("Ошибка: Неверная операция!")

# print("Результат: ", result)

# word = input("Ввкдите слово: ")
# if len(word) <= 8:
#     print("Результат: ", word)
# else:
#     print(word[0], len(word[2:]), word[-1])

watermelon = int(input("Введите килограмм: "))
if watermelon % 2 == 0:
    print("YES")
else:
    print("NO")