import random as rand
import math

def f_i(x, i, P=1, M=1, N=1):
    match i:
        case 1:
            return pow(x, P)/(1+x)
        case 2:
            return 1/(1+x+x**2)
        case 3:
            return 1/(1-x+x**2)
        case 4:
            return (pow(x, M-1)+pow(x, N-1))/(pow(1+x, M+N))
        case 5:
            return pow(x,M)*pow((1-x**2),P)
        case 6:
            return pow(x,M)*pow((1-pow(x, N)),P)
        case 7:
            return math.sin(x)**2

def Monte_Carlo_Integration(a, b, cycle_n, i, p=1, m=1, n=1):
    J = 0
    for j in range(cycle_n):
        gamma_i = rand.random()
        x_i = a + gamma_i*(b-a)
        J += f_i(x_i,i, P=p, M=m, N=n)
    return (b-a)*J/cycle_n


def main():
    num = int(input("Введіть номер прикладу : "))
    gen_n = int(input("Введіть кількіть генерацій N : "))
    match num:
        case 1:
            p_val = int(input("Введіть параметр p : "))
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=p_val, m=1, n=1)
            print(f"Результат обчислень : {integral_value}")
        case 2:
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=1, m=1, n=1)
            print(f"Результат обчислень : {integral_value}")
        case 3:
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=1, m=1, n=1)
            print(f"Результат обчислень : {integral_value}")
        case 4:
            m_val = int(input("Введіть параметр m : "))
            n_val = int(input("Введіть параметр n : "))
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=1, m=m_val, n=n_val)
            print(f"Результат обчислень : {integral_value}")
        case 5:
            p_val = int(input("Введіть параметр p : "))
            m_val = int(input("Введіть параметр m : "))
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=p_val, m=m_val, n=1)
            print(f"Результат обчислень : {integral_value}")
        case 6:
            p_val = int(input("Введіть параметр p : "))
            m_val = int(input("Введіть параметр m : "))
            n_val = int(input("Введіть параметр n : "))
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=p_val, m=m_val, n=n_val)
            print(f"Результат обчислень : {integral_value}")
        case 7:
            integral_value = Monte_Carlo_Integration(0, math.pi/2, cycle_n=gen_n, i=num, p=1, m=1, n=1)
            print(f"Результат обчислень : {integral_value}")
main()