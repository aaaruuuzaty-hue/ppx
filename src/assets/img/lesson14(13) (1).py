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
count = 2

while count <= num:
    if count % 2 == 0:
        print(count, "Четные числа")
    count += 1

# Задача №6

num = int(input("Введите число: "))
summ = 0

while num != 0:
    summ += num
    num = int(input("Введите число: "))

print("Сумма =", summ)


# Задача №7

num_1 = int(input("Введите число: "))
num_2 = 1

while num_2 <= 10:
    print(num_1, "*", num_2, "=", num_1 * num_2)
    num_2 += 1

    # Задача №8

    try:
        count = int(input("Введите количество символов: "))
        symbol = "*"

        while symbol != "*" * count + "*":
            print(symbol)
            symbol += "*"
    except ValueError:
        print("Вы ввели не число")


# Задача №9

num = int(input("Введите число: "))
factorial = 1

while num > 0:
    factorial *= num
    num -= 1

print("Факториал =", factorial)


# Задача №10

num = int(input("Введите число: "))
divider = 1

while divider < num:
    if num % divider == 0:
        print(divider)
    divider += 1


# Задача №11

word = input("Введите слово: ")
num = int(input("Введите число: "))
count = 1

while count <= num:
    print(word)
    count += 1


# Задача №12

num = int(input(": "))

a = 0
b = 1
count = 0

while count < num:
    print(a)
    a, b = b, a + b
    count += 1


# Задача №13
try:
    num = int(input("Введите число: "))
    count = 1

    while count < num:
        if num % count == 0:
            print("Составное")
            break
        else :
            print("Простое")
            break
except ValueError:
    print("Введите число")


# Задача №14
try:
    while True:
        Celsius = int(input("Введите температуру в Цельсиях: "))
        
        Faringate = (Celsius * 1.8) + 32
        Faringate = round(Faringate)
        print(Faringate, "по фарингейту")

        continued = input("Повторить? (да/нет): ")

        if continued.lower() != "да":
            break
except ValueError:
    print("Введите градус в цифрах!")


# Задача №15
try:
    password_true = 1234
    attempt = 3

    while attempt > 0:
        password = int(input("Введите пароль: "))

        if password == password_true:
            print("Доступ открыт")
            break

        attempt -= 1

        if attempt > 0:
            print("Осталось попыток:", attempt) 
        else:
            print("Доступ заблокирован")
            break
except ValueError:
    print("Используйте числа!")