#Вариант 18
#1. Дан целочисленный список A размера 10. Вывести порядковый номер последнего из
#тех его элементов AK, которые удовлетворяют двойному неравенству A1 < AK < A10.
#Если таких элементов нет, то вывести 0.
import random

def PrintList(ListAppend):
    for element in ListAppend:
        print(element, end=' ')
    print()

ListAppend = []
for t in range(10):
    ListAppend.append(random.randint(-100, 100))

print('Исходный массив:', sep='\n')
PrintList(ListAppend)

k = 0  # сюда запоминаем номер последнего подходящего элемента
for i in range(10):
    if ListAppend[0] < ListAppend[i] < ListAppend[9]:
        k = i + 1  # порядковый номер считается с 1

print('Порядковый номер последнего подходящего элемента:', k)