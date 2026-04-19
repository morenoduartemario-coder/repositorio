import random

alumnos = ["Ana", "Luis", "María", "Pedro"]

try:
    elegido = random.choice(alumnos)
    print("Alumno elegido al azar:", elegido)
except IndexError:
    print("La lista está vacía, no se puede elegir un alumno.")
