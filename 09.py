lista1 = []
lista2 = []
lista3 = []

for i in range(2):
    num = float(input('Digite um número: '))
    lista1.append(num)

for i in range(2):
    num = float(input('Digite um número: '))
    lista2.append(num)

for i in range(2):
    lista3.append(lista1[i])
    lista3.append(lista2[i])

print(lista3)