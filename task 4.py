import random as rand
import math

def Fig(i,x,y):
    match i:
        case 1:
            if (-x/6 <= y) and (y <= x/6):
                temp = x**2 + y**2
                if (12*x <= temp) and (temp <= 24*x):
                    return True
        case 2:
            if (abs(x)**(2/3) + abs(y)**(2/3) <= 6**(2/3)):
                return True

def main():
    num = int(input("Введіть номер прикладу : "))
    N = int(input("Введіть кількіть генерацій N : "))
    m = 0.0
    match num:
        case 1:
            for i in range(N):
                rand_x = rand.uniform(0, 24)
                rand_y = rand.uniform(-12,12)
                if Fig(1, rand_x, rand_y):
                    m += 1
            S = m/N*576
            print(f"Площа фігури 1 = {S}")
        case 2:
            for i in range(N):
                rand_x = rand.uniform(-6, 6)
                rand_y = rand.uniform(-6,6)
                if Fig(2, rand_x, rand_y):
                    m += 1
            S = m/N*144
            print(f"Площа фігури 2 = {S}")

main()