t = input('Введите вещественное число -')
k = input('Введите обычное число -')
s = 1.0
v = 1.0

while type(t) != float and type(k) != int:
    try:
        t = float(t)
        k = int(k)
    except ValueError:
        print('Неправильные числа!')

for y in range(1, k+1):
    v *= t/y
    s += v

print('Приближенный ответ = ', s)