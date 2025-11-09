number = int(input())
thousands = number // 1000
hundreds = (number // 100) % 10
tens = (number // 10) % 10
units = number % 10
if thousands == units and hundreds == tens:
    print ('Настоящее')
else:
    print("Кривое")