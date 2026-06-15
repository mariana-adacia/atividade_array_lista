m = int(input("Linhas de A: "))
n = int(input("Colunas de A / Linhas de B: "))
p = int(input("Colunas de B: "))

A = []
B = []

for i in range(m):
    linha = []
    for j in range(n):
        linha.append(float(input(f'A[{i}][{j}]: ')))
    A.append(linha)

for i in range(n):
    linha = []
    for j in range(p):
        linha.append(float(input(f'B[{i}][{j}]: ')))
    B.append(linha)

C = []

for i in range(m):
    linha = []
    for j in range(p):
        soma = 0
        for k in range(n):
            soma += A[i][k] * B[k][j]
        linha.append(soma)
    C.append(linha)

print("Matriz A")
for linha in A:
    print(linha)

print("Matriz B")
for linha in B:
    print(linha)

print("Matriz C")
for linha in C:
    print(linha)