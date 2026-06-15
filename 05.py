lista = []

for i in range(19):  
    valor = float(input(f'Digite o {i+1}° valor: '))
    lista.append(valor)

print(lista)

for i in range(len(lista)):
    if lista[i] == 30:
        print(f'O valor 30 foi encontrado na posição {i}')