A = []
s = 0

for i in range(20):
    num = float(input(f'Digite o {i+1}º valor: '))
    A.append(num)

for i in range(10):
    s = s + (A[i] - A[19 - i]) ** 2

print(f'S = {s}')