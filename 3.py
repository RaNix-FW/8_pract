n = int(input("Введите натуральное число (для вычисления знакопеременной суммы): "))
total = 0

for i in range(1, n + 1):
    total += ((-1) ** (i + 1)) * i

print(total)