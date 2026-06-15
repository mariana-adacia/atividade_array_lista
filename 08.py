vetor1 = []
vetor2 = []
vetor3 = []
soma = 0

for i in range(4):
    num = float(input(f'Digite o {i+1}° número: '))
    vetor1.append(num)

for i in range(4):
    num = float(input(f'Digite o {i+1}° número: '))
    vetor2.append(num)

for i in range(4):
    soma = vetor1[i] + vetor2[i]
    vetor3.append(soma)

print(f'Vetor1: {vetor1}')
print(f'Vetor2: {vetor2}')
print(f'vetor3: {vetor3}')