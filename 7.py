N, K, M = map(int, input().split())
# Прямой путь
way1 = abs(K - M) - 1
# Обратный путь через кольцо
way2 = N - way1 - 2
# Выбираем минимальный
print(min(way1, way2))