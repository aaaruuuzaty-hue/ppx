import random

akkount = {"name": "", "pin": 0, "balance": 0.0}
history = []
categories = set()

print("=== РЕГИСТРАЦИЯ ===")
akkount["name"] = input("Введите имя: ").capitalize().split()
akkount["pin"] = int(input("Введите пин код (4 числа): "))
print(f"Добропожаловать {akkount['name']}!\n")

while True:
    print("=== ГЛАВНОЕ МЕНЮ ===")
    print("1. Баланс")
    print("2. Пополнить")
    print("3. Снять")
    print("4. История операций")
    print("5. Категории")
    print("6. Выход")

    choice = input("Выбор: ").strip()

    if choice == "1":
        print(f"Ваш баланс составляет: {akkount['balance']}")
    
    elif choice == "2":

        try:
            replenishment_amount = float(input("Сумма пополнения: "))
            if replenishment_amount <= 0:
                print("Сумма должна быть больше нуля!")
                continue

            akkount["balance"] += replenishment_amount
            check = random.randint(111111, 999999)
            history.append(("Пополнение", replenishment_amount, "Доход", check))
            categories.add("Доход")

            print(f"Ваш баланс пополнен на: {replenishment_amount}. Чек {check} \nВаш баланс состовляет: {akkount["balance"]}")
        
        except ValueError:
            print("Введите корректную сумму.")
        

    elif choice == "3":
        try:
            withdrawal_amount = float(input("Сумма вывода: "))
            category = input("Категория: ").strip().capitalize()

            if withdrawal_amount <= 0:
                print("Сумма должна быть больше нуля!")

            elif withdrawal_amount > akkount["balance"]:
                print("Недостаточно средств!")

            else:
                akkount["balance"] -= withdrawal_amount
                check = random.randint(111111, 999999)
                history.append(("Снятие", withdrawal_amount, category, check))
                categories.add(category)

                print(f"С вашего баланса вычтено: {withdrawal_amount}. Чек {check}\nВаш баланс состовляет: {akkount["balance"]}")

        except ValueError:
            print("Введите корректную сумму.")

    elif choice == "4":
        if not history:
            print("Нет истории.")
        else:
            history = [replenishment_amount, withdrawal_amount]
            print(f"История:\nДоход: {replenishment_amount}, Зарплата, 847291\nРасход: {withdrawal_amount}, Еда, 302915")

    elif choice == "5":
        print("Категории расходов:")
        if categories:
            for category in categories:
                print("-", category)
        else:
            print("Категорий пока нет.")
        print(f"Всего категорий: {len(categories)}")

    elif choice == "6":
        exit = input("Закрыть программу?\n1. Да\n2. Нет\n>>> ")
        if exit == "1":
            print("Спасибо за сеанс.")
            break

        elif exit == "2":
            continue


    else:
        print("Выберите пункт от 1 до 6!")
        continue
