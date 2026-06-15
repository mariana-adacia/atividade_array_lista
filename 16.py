A = []

for i in range(128):
    num = int(input(f'Digite o {i+1}º elemento: '))
    A.append(num)

K = int(input('Digite a chave K: '))

encontrou = False

for i in range(128):
    if A[i] == K:
        print(f'Chave encontrada na posição {i}')
        encontrou = True
        break

if encontrou == False:
    print('CHAVE K NÃO ENCONTRADA')