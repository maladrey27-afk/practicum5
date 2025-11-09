n = int(input())
# Определяем последнюю цифру числа
last_symbol = n % 10
# Определяем правильное склонение
if 11 <= n <= 14:
    print(n, "попугаев")
elif last_symbol == 1:
    print(n, "попугай")
elif 2 <= last_symbol <= 4:
    print(n, "попугая")
else:
    print(n, "попугаев")