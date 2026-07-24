# # Типы данных: str, int, float, bool
# # Метод - функция которую можно вызвать у данного

# # Методы строк для проверок

# # строка.isdigit() - возвращает True, если строка полностью состоит из чисел,
# # иначе False
# x = "a255"
# print( x.isdigit() )

# age = input("Введите ваш возраст: ")

# if age.isdigit():
#     age = int(age)

#     if age >= 30:
#         print("Вы попали на вечеринку Джеффри")
#     else:
#         print("Вам нельзя на вечеринку XD")
# else:
#     print("Можно вписать только число!")


# # строка.isalpha() - проверяет состоит ли строка только из букв
# y = "apple"
# print( y.isalpha() )

# # строка.isalnum() - проверяет состоит ли строка из БУКВ и ЧИСЕЛ
# z = "123."
# print( not z.isalnum() )

# # строка.islower() - проверяет состоит ли строка из букв нижнего регистра
# # строка.isupper() - проверяет состоит ли строка из букв верхнего регистра
# x1 = "adilet"
# print( x1.islower() )

# fullname = input("Введите фамилию и имя большими буквами: ")

# if fullname.isupper():
#     print("Все верно. Мы сняли с вашего счета все ваши сбережения.")
# else:
#     print("НАДО БОЛЬШИМИ!")

# # строка.isspace() - проверяет состоит ли строка из неотображемых символов
# y1 = "     "
# print( y1.isspace() )

# # Знак экранирования делает перенос строки
# print("apple\npear")

# # строка.istitle() - проверяет начинается ли строка с верхнего регистра
# z1 = "Adilet"
# print( z1.istitle() )

# # строка.startswith(подстрока) - проверяет начинается ли строка с подстроки
# # строка.endswith(подстрока) - проверяет заканчивается ли строка с подстроки
# x2 = "hello, my name is Anton"
# print( x2.startswith("hello") )

# response = input("Привет! Я бот. Че хочешь?\n=> ").lower().strip()

# if response.startswith("привет"):
#     print("салам-пополам")
# elif response.startswith("ты"):
#     print("ээ сам такой")
# elif response.startswith("пока"):
#     print("давай давай всем не давай")
# else:
#     print("ээ ты че про мою маму сказал??")

# # Оператор in (в)
# # Можно использовать чтобы проверить находится ли в строке другая строка
# y2 = "Я так люблю киви ммм маленькие вкусные"

# print( "ю" in y2 )



bot = input( "Опа, новый пользователь?\nЯ твой персональный, ограниченный\nв умственных способностях бот.\n То есть я ничем от тебя не отлечаюсь.\n Ладно говори чё хотел?\n=>" ).lower().strip()

if bot.startswith("привет"):
    print("Ты б что-нибудь по интереснее придумал?")
elif bot.startswith("здарова"):
    print("даров, даров")
elif bot.startswith("кто ты"):
    print("кто Я?")
    if bot.startswith("кто ты") == input("да"):
        print("я так, просто\n:Альрон")
    elif bot.startswith("кто ты") == "нет":
        print("а, ну тогда ладно")
    else:
        print("я нихрена не понимаю")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith(""):
    print("")
elif bot.startswith("прощай"):
    print("прощай, хорошего денёчка.")
else:
    print("")