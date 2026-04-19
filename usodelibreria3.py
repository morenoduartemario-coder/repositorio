import statistics

calificaciones = [85, 90, 70, 100]

try:
    promedio = statistics.mean(calificaciones)
    print("Promedio del grupo:", promedio)
except statistics.StatisticsError:
    print("No se puede calcular el promedio de una lista vacía.")
