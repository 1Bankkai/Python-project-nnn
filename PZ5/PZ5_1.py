#Вариант 18
#1. Составить программу, в которой функция генерирует четырехзначное число и
#определяет, есть ли в числе одинаковые цифры.

def nn(n):
    n1 = n // 1000
    n2 = n // 100 %10
    n3 = n // 10% 10
    n4 = n %10

    if n1 ==n2 or n1 == n3 or n1 == n4 or n2 == n3 or n2==n4 or n3==n4:
        return True
    return False

n = input('Введите 4значное число -')
while type(n) != int:
    try:
        n = int(n)
    except ValueError:
        print('Вы ввели не число!')

if nn(n):
    print('В числе есть одинаковые числа')
else:
    print('Числа разные')

