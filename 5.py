# Ввод данных
weight = float(input())  # вес в кг
height = float(input())  # рост в см
# Перевод роста в метры и расчет ИМТ
height_m = height / 100
bmi = weight / (height_m ** 2)
if bmi < 16:
    print("выраженный дефицит массы тела")
elif 16 <= bmi < 18.5:
    print("недостаточная масса тела")
elif 18.5 <= bmi < 25:
    print("норма")
elif 25 <= bmi < 30:
    print("избыточная масса тела")
elif 30 <= bmi < 35:
    print("ожирение первой степени")
elif 35 <= bmi < 40:
    print("ожирение второй степени")
else:
    print("ожирение третьей степени")