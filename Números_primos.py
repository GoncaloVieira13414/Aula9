import time
num = int(input("Introduza um número: "))
divisores=0
for x in range (1, num+1, 1):
    if num % x == 0:
        time.sleep(1)
        print(f"Divisor encontrado:{x}")
        divisores += 1
if divisores > 2:
    time.sleep(1.5)
    print("\nNão é um número primo!")
else:
    time.sleep(1.5)
    print("\nÉ um número primo!")