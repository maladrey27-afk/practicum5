n = int(input())
galleons = n // (17 * 29)
remaining = n % (17 * 29)
sickles = remaining // 29
knuts = remaining % 29
# Вывод только ненулевых значений
if galleons > 0:
    print(galleons, "галлеон")
if sickles > 0:
    print(sickles, "сикль")
if knuts > 0:
    print(knuts, "кнат")