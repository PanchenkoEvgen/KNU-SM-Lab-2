import random as rand
import math

def f_i(x, i, A=1, B=1, P=1, M=1, N=1):
    match i:
        case 1:
            return pow(x, M-1)/pow(x+1,M+N)
        case 2:
            return 1/((A**2 + x**2)*(B**2 + x**2))
        case 3:
            return math.log(1/x)/(1+x**2)
        case 4:
            n = 11/2
            return pow(x, n-1)*math.exp(-x)    

def Monte_Carlo_Integration(a, b, cycle_n, i, p=1, m=1, n=1, a_par = 1, b_par = 1):
    J = 0
    for j in range(cycle_n):
        gamma_i = rand.random()
        x_i = a + gamma_i*(b-a)
        J += f_i(x_i,i,A=a_par,B=b_par, P=p, M=m, N=n)
    return (b-a)*J/cycle_n

def main():
    num = int(input("Введіть номер прикладу : "))
    gen_n = int(input("Введіть кількіть генерацій N : "))
    match num:
        case 1:
            m_val = int(input("Введіть параметр m : "))
            n_val = int(input("Введіть параметр n : "))
            integral_value = Monte_Carlo_Integration(0, 1000000, cycle_n=gen_n, i=num, p=1, m=m_val, n=n_val)
            print(f"Результат обчислень : {integral_value}")
        case 2:
            a_val = int(input("Введіть параметр a : "))
            b_val = int(input("Введіть параметр b : "))
            integral_value = Monte_Carlo_Integration(0, 1000000, cycle_n=gen_n, i=num, p=1, m=1, n=1, a_par=a_val, b_par=b_val)
            print(f"Результат обчислень : {integral_value}")
        case 3:
            integral_value = Monte_Carlo_Integration(0, 1, cycle_n=gen_n, i=num, p=1, m=1, n=1)
            print(f"Результат обчислень : {integral_value}")
        case 4:
            integral_value = Monte_Carlo_Integration(0, 1000000, cycle_n=gen_n, i=num, p=1, m=1, n=1)
            print(f"Результат обчислень : {integral_value}")

main()