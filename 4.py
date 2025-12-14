import math

amount = int(input("Введите стартовое количество организмов: "))
increase = float(input("Введите среднесуточное увеличение в процентах: "))
days = int(input("Введите количество дней для размножения: "))

# Выводим начальное состояние (день 0)
print(f"день 1, {amount} организмов")

# Для каждого следующего дня с 2 по n включительно
for day_cycle in range(2, days + 1):
    amount = amount * (1 + increase / 100)  # увеличиваем популяцию на p процентов
    print(f"день {day_cycle}, {math.floor(amount)} организмов")