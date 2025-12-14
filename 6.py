import random

# Генерируем случайное число от 1 до 10
secret_number = random.randint(1, 10)
print("Я загадал число от 1 до 10. Попробуй его угадать за 3 попытки!\n")

# Устанавливаем флаг для проверки, угадал ли пользователь число
guessed = False

# Даём пользователю 3 попытки
for attempt in range(1, 4):
    guess = int(input(f"Попытка {attempt} из 3. Введи число от 1 до 10: "))

    if guess == secret_number:
        print(f"🎉 Угадали! Это действительно число {secret_number}!")
        guessed = True
        break  # Прерываем цикл, так как число угадано
    else:
        if guess < secret_number:
            print("Неверно! Загаданное число БОЛЬШЕ.")
        else:
            print("Неверно! Загаданное число МЕНЬШЕ.")
        print()  # Пустая строка для разделения попыток

# Если после 3 попыток число не угадано
if not guessed:
    print(f"\nК сожалению, все попытки исчерпаны. Я загадал число {secret_number}.")