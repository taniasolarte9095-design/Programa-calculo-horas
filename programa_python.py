###Alumno: Tania Alejandra Solarte Delgado
###Ingenieria de Sistemas
###UNAD
###Problema5: Problema 5: Una matriz registra las horas trabajadas por un equipo durante la semana: [Nombre del Recurso, Lunes, Martes, ..., Viernes]. Necesitas calcular el total de horas semanales por persona y señalar si alguien excedió las horas estándar.Requisitos de Desarrollo-Matriz: Crear una matriz con 4 recursos y horas trabajadas por día (valores numéricos).-Módulos: Se requiere un módulo (función) para calcular la suma total de horas semanales por recurso y clasificar su jornada.-Lógica de Negocio:✓Calcular la suma de horas para cada recurso.✓Clasificar la jornada como "Sobretiempo" si el total de horas es mayor al umbral de 40 horas.✓Clasificar como "Horario Estándar" o inferior si no excede el umbral.-Salida: Imprimir el nombre de cada recurso, su total de horas semanales y la clasificación de su jornada.


# Matriz con los recursos y horas trabajadas de lunes a viernes
# Formato:
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Ana", 8, 9, 8, 8, 9],
    ["Carlos", 10, 9, 9, 8, 10],
    ["María", 7, 8, 8, 7, 8],
    ["Luis", 9, 9, 8, 9, 9]
]

# Función para calcular total de horas y clasificación
def calcular_horas(recurso):
    nombre = recurso[0]
    horas = recurso[1:]

    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion


# Mostrar resultados
print("REPORTE SEMANAL DE HORAS\n")

for recurso in recursos:
    nombre, total, clasificacion = calcular_horas(recurso)

    print(f"Recurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    