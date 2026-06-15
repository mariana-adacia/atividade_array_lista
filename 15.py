vetor = []

for i in range(5):
    num = float(input(f'Digite o {i+1} número: '))
    vetor.append(num)

for i in reversed(vetor):
    print(i)