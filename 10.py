A = []
soma = 0
cont = 0

for i in range(3):
    num = float(input('Digite um número: '))
    A.append(num)

for i in range(3):
    soma = soma + (i / A[i])

    if i < A[i]:
        cont += 1

print(f"{soma:.2f}")
print(f'Foram encotrados {cont} termos com numerador menor que o denominador')