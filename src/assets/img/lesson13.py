bank = input("Выберите кредит(1) или рассрочка(2): ")

if bank == "1":
    sum = int(input("Сумма(сомы): "))
    month = int(input("Срок(месяцы): "))

    sum_credit = sum - (sum * (1 - 22 / 100))
    result_sum = sum + sum_credit
    result_month = result_sum / month
    print(round(result_sum), " с процентом 12%\n", "В месяц:", round(result_month))

elif bank == "2":
    sum = int(input("Сумма(сомы): "))
    contribution = int(input("Взнос: "))
    month = int(input("Срок(месяцы): "))

    deduction = sum - contribution
    sum_installment = deduction - (deduction * (1 - 12 / 100))
    result_sum = deduction + sum_installment
    result_month = result_sum / month
    print(round(result_sum), " с процентом 12%\n", "В месяц:", round(result_month))

elif bank.isalpha():
    print("Нельзя вводить буквы!")

elif int < 0:
    print("Нельзя вводить отрицательное значение!")

else:
    print("Error")