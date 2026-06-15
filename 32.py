X = []

n = int(input("Quantidade de alunos: "))

for i in range(n):
    idade = int(input("Idade: "))
    sexo = int(input("Sexo (0 ou 1): "))
    curso = int(input("Curso: "))
    nota = float(input("Nota: "))
    X.append([idade, sexo, curso, nota])

melhor_nota = -1
matricula = -1

for i in range(n):
    if X[i][1] == 0 and X[i][2] == 6:
        if X[i][3] > melhor_nota:
            melhor_nota = X[i][3]
            matricula = i

print("Matrícula:", matricula)
print("Nota:", melhor_nota)