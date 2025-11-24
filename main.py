import random

is_massive = False
massive = []
n = 0
m = 0

def input_dimensions(a, b):
    # Задать размерность массива
    global n, m
    n = a
    m = b

def create_array(is_auto):
    # Заполнение массива
    global massive
    massive = []
    if is_auto:
        for i in range(n):
            i_line = []
            for j in range(m):
                i_line.append(random.randint(1, 100))
            massive.append(i_line)
    else:
        for i in range(n):
            i_line = []
            for j in range(m):
                try:
                    x = int(input(f'Введите число под индексом {i} {j}: '))
                except Exception:
                    print(f'Произошла ошибка, эллемент по индексом {i} {j} был задан как число 0')
                    x = 0
                i_line.append(x)
            massive.append(i_line)

def show_array(massive):
    # Отобразить массив
    print(f'Заданный массив с размерностью {n} {m}')
    for line in massive:
        print(line)

def function_14():
    # Получить новый массив путем деления всех элементов данного
    # массива на его больший по модулю элемент
    max_abs = 0
    for line in massive:
        for e in line:
            if abs(e) > max_abs:
                max_abs = e
    if max_abs == 0:
        print('Хотябы один элемент массива должен быть не ноль')
        return [0]
    
    new_massive = []
    for i in range(n):
        i_line = []
        for j in range(m):
            i_line.append(massive[i][j]/max_abs)
        new_massive.append(i_line)

    return new_massive

def function_17(massive):
    # Упорядочить по возрастанию элементы каждого столбца массива
    reversed_array = []
    for j in range(m):
        j_line = []
        for i in range(n):
            j_line.append(massive[i][j])
        j_line.sort()
        reversed_array.append(j_line)

    sorted_array = []
    for j in range(n):
        j_line = []
        for i in range(m):
            j_line.append(reversed_array[i][j])
        sorted_array.append(j_line)
    
    return sorted_array
    
def function_18(massive):
    # Поменять местами первую и последнюю строки
    first_line = massive[0]
    last_line = massive[-1]
    new_massive = []
    new_massive.append(last_line)
    for i in range(n):
        if i == 0 or i == n-1:
            continue
        new_massive.append(massive[i])
    new_massive.append(first_line)

    return new_massive

def function_21(massive):
    # Найти столбец с наибольшей суммой элементов.
    reversed_array = []
    for j in range(m):
        j_line = []
        for i in range(n):
            j_line.append(massive[i][j])
        reversed_array.append(j_line)

    max_column = None
    max_column_sum = 0
    max_column_index = 0
    for i in range(m):
        if sum(reversed_array[i]) > max_column_sum:
            max_column_sum = sum(reversed_array[i])
            max_column_index = i
            max_column = reversed_array[i]

    return max_column_index, max_column, max_column_sum

def function_24(massive):
    # Найти номер строки и столбца максимального элемента массива.
    max_element = 0
    l_index = 0
    c_index = 0
    for i in range(n):
        for j in range(m):
            if massive[i][j] > max_element:
                max_element = massive[i][j]
                l_index = i
                c_index = j

    return l_index, c_index, max_element

while True:
    print('-'*15)
    print('ВЫБЕРИТЕ ДЕЙСТВИЕ')
    print('1 - Ввести размерность массива')
    print('2 - Задать значения массива')
    print('3 - Отобразить массив')
    print('0 - Выход')
    print('---= Действия с массивом =---')
    print('a - Получить новый массив путем деления всех элементов' \
    ' данного массива на его больший по модулю элемент')
    print('b - Упорядочить по возрастанию элементы каждого столбца массива')
    print('c - Поменять местами первую и последнюю строки')
    print('d - Найти столбец с наибольшей суммой элементов')
    print('e - Найти номер строки и столбца максимального элемента массива')

    task = input('Ввод: ')
    if task == '1':
        try:
            n = int(input('Введите число строк в массиве: '))
            m = int(input('Введите столбцов строк в массиве: '))
            if n >= 0 and m >= 0:
                input_dimensions(n, m)
                print('Успешно')
            else:
                print("Произошла ошибка, число строк и столбцов должно быть целым положительным числом")
                back = input('Назад...')
        except Exception:
            print("Произошла ошибка, число строк и столбцов должно быть целым положительным числом")
            back = input('Назад...')
    elif task == '2':
        choice = int(input("0 - автозаполнение | 1 - заполнение вручную: "))
        if choice == 1:
            create_array(False)
        elif choice == 0:
            create_array(True)
        else:
            print('Ошибка. Массив был автозаполнен')
            create_array(True)

        back = input('Назад...')

    elif task == '3':
        show_array(massive)
        back = input('Назад...')
    elif task == '0':
        print('До свидания')
        break
    elif task == 'a':
        new_massive = function_14()
        show_array(new_massive)

        print('Заменить старый массив новым?')
        print('1 - Да / 0 - Нет')
        choice = int(input('Ввод: '))
        if choice == 1:
            print("Замена массива")
            massive = new_massive
        else:
            print("Массив не был заменён")

        back = input('Назад...')

    elif task == 'b':
        new_massive = function_17(massive)
        show_array(new_massive)

        print('Заменить старый массив новым?')
        print('1 - Да / 0 - Нет')
        choice = int(input('Ввод: '))
        if choice == 1:
            print("Замена массива")
            massive = new_massive
        else:
            print("Массив не был заменён")

        back = input('Назад...')

    elif task == 'c':
        new_massive = function_18(massive)
        show_array(new_massive)

        print('Заменить старый массив новым?')
        print('1 - Да / 0 - Нет')
        choice = int(input('Ввод: '))
        if choice == 1:
            print("Замена массива")
            massive = new_massive
        else:
            print("Массив не был заменён")

        back = input('Назад...')
    
    elif task == 'd':
        max_column_index, max_column, max_column_sum = function_21(massive)
        print(f'Столбец с наибольшей суммой элементов: {max_column_index}')
        print(f'Элементы столбца: {max_column}')
        print(f'Сумма элементов: {max_column_sum}')

        back = input('Назад...')

    elif task == 'e':
        l_index, c_index, max_element = function_24(massive)
        print(f'Максимальный элемент {max_element} найден в строке {l_index} и столбце {c_index}')

        back = input('Назад...')