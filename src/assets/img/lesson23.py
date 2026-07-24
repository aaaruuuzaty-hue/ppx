# import time
# import asyncio
# # asyncio - встроенный в Python модуль созданный для асинхронного 
# # программирования.

# # Синхронность
# # print("Привет")
# # time.sleep(3)
# # print("Пока")

# # Асинхронность может выполнять несколько задач одновременно

# # Асинхронная операция - операция которая занимает реальное время.
# # Запись данных в файл занимает реальное время.
# # Общение по сети занимает реальное время.

# # async ключевое слово
# # async def hello():
# #     await asyncio.sleep(3)
# #     print("Hello")

# # asyncio.run(hello())

# # Одновременная работа нескольких задач

# # async - обозначение асинхронной функции  и может в моменте приостановиться
# async def download():
#     print("Начали скачивание")
#     # await - дожидается выполнения асинхронной операции
#     await asyncio.sleep(3)
#     print("Скачано")

# async def send_email():
#     print("Отправлено письмо")
#     await asyncio.sleep(5)
#     print("Письмо отправлено")

# async def send_message():
#     print("Отправляем сообщение вашему другу")
#     await asyncio.sleep(2)
#     print("Сообщение отправлено")

# # asyncio.gather - выполняет несколько асинхронных функций одновременно
# async def main():
#     await asyncio.gather(
#         download(),
#         send_email(),
#         send_message()
#     )

# # asyncio.run() - запускает функцию с асинхронностью
# asyncio.run(main())

# async обозначет что функция асинхронная и может в моменте приостановится.
# await обозначает что асинх. функция должна ждать выполнения асинх. операции.
# asyncio.gather() - вызывает несколько асинх. функций одновременно.
# asyncio.run() - вызывает асинх. функцию. Обычно туда ложат главную функцию

# # Если вызвать асинх. функцию, которая возвращает что-то, сохранить результат
# # в переменную и вывести, то мы увидем объект Coroutine
# # Объект Coroutine - ссылка на объект, которая хранит информацию о текущих
# # переменных функции и о том, что надо сделать, когда придет время.
# async def greet():
#     print("Welcome!")
#     return 5

# result = asyncio.run(greet())
# print(result)

# pip install bs4

import asyncio
from bs4 import BeautifulSoup
import aiohttp

url = "https://softech.kg/phones/nothing/"

async def main():
    # Обратиться по интернету к сайту и получить его HTML-код в виде строки
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            html = await response.text()

    soup = BeautifulSoup(html, "html.parser")
    titles = soup.find_all("a", class_="ds-module-title")

    for t in titles:
        print(t.text)

asyncio.run(main())