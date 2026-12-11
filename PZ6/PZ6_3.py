 #Дан список размера N, все элементы которого, кроме первого, упорядочены по
#возрастанию. Сделать список упорядоченным, переместив первый элемент на новую
#позицию.
import random

def PrintList(ListAppend):
    for element in ListAppend:
        print(element, end=' ')
    print()

# создаём список: сначала случайный первый элемент, потом отсортированный хвост
tail = []
t = 0
while t < 9:
    tail.append(random.randint(-100, 100))
    t += 1
tail.sort()

ListAppend = [random.randint(-100, 100)] + tail

print('Исходный массив:', sep='\n')
PrintList(ListAppend)

x = ListAppend[0]  # запоминаем первый элемент
i = 1
while i < len(ListAppend) and ListAppend[i] < x:
    ListAppend[i - 1] = ListAppend[i]  # сдвигаем меньшие элементы влево
    i += 1
ListAppend[i - 1] = x  # ставим элемент на освободившееся место

print('Полученный список:', sep='\n')
PrintList(ListAppend)