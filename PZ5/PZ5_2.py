def PowerA234(a,b,c,d):
    b[0] = a *a
    c[0] = b[0]*a
    d[0] = c[0]*a

for i in range(1,6):
    while True:
        try:
            a = int(input('Введите число - '))
            break
        except ValueError:
            print('неправильно ввели')

    b = [0]
    c= [0]
    d=[0]

    PowerA234(a,b,c,d)
    print(f'a = {a} , A**2 = {b} , A**3 = {c} a**4 = {d}')
    break







