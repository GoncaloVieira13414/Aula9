# a minha versão:
num = int(input("Introduz um número: "))
num_total= (num * 10) + num
mult=0
for x in range (num, num_total, num):
    mult += 1
    print(f"{num} x {mult} = {x}")

# versão do professor:
#num = int(input("Introduz um número: "))
#for x in range(1,11):
    #print('{} x {} = {}'.format(num,x,num*x))