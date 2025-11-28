num_secret = 5
print("Tenta adivinhar o número de 1 a 5")
num_tentativa = int(input("Introduz aqui:"))
while num_tentativa != num_secret:
    num_tentativa = int(input("Introduz aqui:"))
    if num_tentativa == num_secret:
        print("Acertaste!",f"O teu número da sorte é {num_secret}!")
for x in range(num_secret,51,num_secret):
    print('{}'.format(x))
print("\nContagem Múltipla Concluída!")