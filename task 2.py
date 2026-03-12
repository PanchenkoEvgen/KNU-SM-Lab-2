import random as rand
import math

def f(u):
    return math.exp(-u**2/2)

def Monte_Carlo_Integration(a, b, cycle_n):
    J = 0
    for j in range(cycle_n):
        gamma_i = rand.random()
        u_i = a + gamma_i*(b-a)
        J += f(u_i)
    return (b-a)*J/cycle_n

def main():
    x_i = 0.6
    gen_n = int(input("Введіть кількіть генерацій N : "))
    integral_value = Monte_Carlo_Integration(0, x_i, cycle_n=gen_n)
    print(f"Результат обчислень : {1/math.sqrt(2*math.pi)*(integral_value)}")

main()