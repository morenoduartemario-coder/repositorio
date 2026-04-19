import math

numeros = [9, 16, -4, 25]

for n in numeros:
    try:
        raiz = math.sqrt(n)
        print(f"La raíz cuadrada de {n} es {raiz}")
    except ValueError:
        print(f"No se puede calcular raíz cuadrada de {n} (número negativo)")
