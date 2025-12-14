all_even = True
print("Данная программа проверяет - все числа чётные, или нет\n")
for inp_repeats in range(1, 11):
    num = int(input(f"Введите {inp_repeats}-ое число: "))
    if num % 2 != 0:  # если число нечетное
        all_even = False

if all_even:
    print("YES")
else:
    print("NO")