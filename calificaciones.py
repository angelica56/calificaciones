estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resultados = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante
    
    promedio = sum(calificaciones) / len(calificaciones)
    maximo = max(calificaciones)
    minimo = min(calificaciones)
    
    resultados[nombre] = {
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }

print(f"Resultados:")

for nombre, datos in resultados.items():
    print(f"{nombre}: {datos}")


mejor_estudiante, datos_mejor = max(
    resultados.items(),
    key=lambda item: item[1]["promedio"]
)

print(f"Mayor promedio:")
print(f"{mejor_estudiante} con {datos_mejor['promedio']:.2f}")
