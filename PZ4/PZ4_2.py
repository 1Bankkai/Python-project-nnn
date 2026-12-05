a = input('Введите положительное число -')
b = input('Введите положительное число больше первого -')

while type(a) != int or type(b) != int:
    try:
        a = int(a)
        b = int(b)
    except ValueError:
        print('Вы ввели не числа!');break

if a<b:
    for i in range(a,b+1):
        for t in range(i):
            print(i,end ="")
else:
    print('Число b<a')