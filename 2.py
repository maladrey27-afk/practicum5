xc = int(input("xc = "))
yc = int(input("yc = "))
r = int(input("r = "))
x = int(input("x = "))
y = int(input("y = "))
# Вычисляем квадрат расстояния от центра до точки
distance_squared = (x - xc)**2 + (y - yc)**2
# Сравниваем с квадратом радиуса (чтобы избежать корня)
if distance_squared < r**2:
    print("Точка внутри окружности")
elif distance_squared == r**2:
    print("Точка на окружности")
else:
    print("Точка снаружи окружности")