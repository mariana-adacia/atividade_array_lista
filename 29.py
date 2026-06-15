A = []
B = []

for i in range(7):
    A.append([float(input(f'A[{i}][0]: '))])

for i in range(7):
    B.append([float(input(f'B[{i}][0]: '))])

C = []

for i in range(7):
    C.append([A[i][0], B[i][0]])

for i in range(7):
    print(C[i])