import numpy as np
import random

is_massive = False
massive = []
n = 0
m = 0

def input_dimensions(a, b):
    global n, m
    n = a
    m = b

def create_array(is_auto):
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
                x = int(input(f'Введите число под индексом {i} {j}: '))
                i_line.append(x)
            massive.append(i_line)

def show_array():
    print(f'Заданный массив с размерностью {n} {m}')
    for line in massive:
        print(line)
