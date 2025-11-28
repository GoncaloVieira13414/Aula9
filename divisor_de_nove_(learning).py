a = int(input("Introduza um número: "))
for x in range(1, a+1, 1):
    if a % x == 0:
        print("Divisor de nove!",+x)
        break
    else:
        print("Não é divisor de nove!",+x)
        break