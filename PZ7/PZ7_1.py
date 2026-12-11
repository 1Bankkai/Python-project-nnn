#Вариант 18
#1. Дана строка. Преобразовать в ней все строчные буквы (как латинские, так и русские)
#в прописные, а прописные — в строчные.
import random

try:
    # Генерируем случайную строку из букв и символов
    d = int(input('Введи длину строки: '))
    if d <= 0:
        raise ValueError('Длина строки должна быть положительным числом.')

    String_1 = []
    t = 0
    while t < d:
        String_1.append(chr(random.randint(33, 1150)))  # диапазон захватывает латиницу и кириллицу
        t += 1

    New_String = ''.join(String_1)  # преобразование списка в строку

    print('Исходная строка: ')
    print(New_String)

    # Меняем регистр каждого символа
    Result = New_String.swapcase()

    print('Строка со сменой регистра: ')
    print(Result)

except ValueError as ve:
    print('Ошибка ввода:', ve)
except Exception as e:
    print('Произошла ошибка:', e)