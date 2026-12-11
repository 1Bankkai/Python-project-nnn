#Дано число R и список размера N. Найти два различных элемента списка, сумма
#которых наиболее близка к числу R, и вывести эти элементы в порядке возрастания
#их индексов (определение наиболее близких чисел - то есть такой элемент AK, для
#которого величина |AK - R| является минимальной).

import random

def PrintList(ListAppend):
    for element in ListAppend:
        print(element, end=' ')
    print()

d = int(input('Введи размер массива: '))
R = int(input('Введи число R: '))

ListAppend = []
t = 0
while t < d:
    ListAppend.append(random.randint(-100, 100))
    t += 1

print('Исходный массив:', sep='\n')
PrintList(ListAppend)

best_diff = None  # минимальное отклонение суммы от R
i1, i2 = 0, 1     # индексы лучшей пары

for i in range(d - 1):
    for j in range(i + 1, d):
        diff = abs(ListAppend[i] + ListAppend[j] - R)
        if best_diff is None or diff < best_diff:
            best_diff = diff
            i1, i2 = i, j

print('Найденные элементы:', ListAppend[i1], 'и', ListAppend[i2])