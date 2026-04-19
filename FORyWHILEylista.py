numeros = [3, 7, 10, 15, 20]
buscado = 10
i = 0
encontrado = False

while i < len(numeros) and not encontrado:
    if numeros[i] == buscado:
        encontrado = True
    i += 1

if encontrado:
    print("Número encontrado en la lista.")
else:
    print("Número no encontrado.")
