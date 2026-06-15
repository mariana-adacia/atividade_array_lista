vetor1 = []
vetor2 = []

for i in range(10):
    num = float(input('Digite um número: '))
    vetor1.append(num)

for i in range(10):
    if i % 2 == 0:
        vetor2.append(vetor1[i] * 3)
    else:
        vetor2.append(vetor1[i] / 2)

print('Vetor 1:', vetor1)
print('Vetor 2:', vetor2)