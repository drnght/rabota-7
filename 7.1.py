numbers = [9, 11, 19, 23, 45]
you_number = int(input("Введите число: "))
print(f"\nЗагаданные числа: {numbers}")
print(f"Ваше число: {you_number}")
if you_number in numbers:
    print("Поздравляю, Вы угадали число!")
else:
    print("Нет такого числа!")