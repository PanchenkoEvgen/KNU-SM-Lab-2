import random as rand

def Fig(x, y, z):
    return (y*y + z*z <= 1) and (x*x + z*z <= 1)

def main():
    N = int(input("Введіть кількість генерацій N : "))
    m = 0.0

    for i in range(N):
        rand_x = rand.uniform(-1, 1)
        rand_y = rand.uniform(-1, 1)
        rand_z = rand.uniform(-1, 1)

        if Fig(rand_x, rand_y, rand_z):
            m += 1

    V = m/N * 8   # об’єм куба [-1,1]^3
    print(f"Об'єм фігури = {V}")

main()