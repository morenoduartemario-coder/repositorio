# Solicitar tres calificaciones
c1 = float(input("Ingresa la primera calificación: "))
c2 = float(input("Ingresa la segunda calificación: "))
c3 = float(input("Ingresa la tercera calificación: "))

# Calcular el promedio
promedio = (c1 + c2 + c3) / 3

# Evaluar si aprueba o reprueba
if promedio >= 70:
    print(f"El alumno aprobó con un promedio de {promedio:.2f}")
else:
    print(f"El alumno reprobó con un promedio de {promedio:.2f}")
