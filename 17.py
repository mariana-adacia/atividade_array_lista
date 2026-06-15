A = []

for i in range(128):
    num = int(input(f'Digite o {i+1}º elemento: '))
    A.append(num)

K = int(input('Digite a chave K: '))

inicio = 0
fim = 127
encontrou = False

while inicio <= fim:
    meio = (inicio + fim) // 2

    if A[meio] == K:
        print(f'Chave encontrada na posição {meio}')
        encontrou = True
        break

    elif K < A[meio]:
        fim = meio - 1

    else:
        inicio = meio + 1

if encontrou == False:
    print('CHAVE K NÃO ENCONTRADA')