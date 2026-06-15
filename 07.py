lista = []

for i in range(5):
    num = float(input('Digite um número: '))
    lista.append(num)
    
lista.reverse()

for num in lista:
    print(num)