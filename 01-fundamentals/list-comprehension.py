x = int(input())
y = int(input())
z = int(input())
n = int(input())

resultado = []
for i in range(x + 1):
    for j in range(y + 1):
        for k in range(z + 1):
            if i + j + k != n:
                resultado.append([i, j, k])

# lista = [
#     [i, j, k]
#     for i in range(x + 1)
#     for j in range(y + 1)
#     for k in range(z + 1)
#     if i + j + z != n
# ]

print(resultado)
