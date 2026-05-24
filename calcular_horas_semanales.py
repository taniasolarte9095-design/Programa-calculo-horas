#Alumna: Tania Alejandra Solarte Delgado
#Programa: Ingenieria de Sistemas
#Curso: Fundamentos de Programacion
#Universidad: UNAD
#UDR El Bordo
#Problema 5: Una matriz registra las horas trabajadas por un equipo durante la semana:
#[Nombre del Recurso, Lunes, Martes, ..., Viernes]. Necesitas calcular el total de horas semanales 
# por persona y señalar si alguien excedió las horas estándar.




matriz_horas = [["Sandra",8,9,5,9,4],
          ["Jorge",9,8,6,10,5],
          ["Lucia",7,6,8,7,6],
          ["Carlos",10,9,7,8,9]]

def calcular_horas(recurso):
        
        nombre = recurso[0]
        horas = recurso[1:]

        total_horas = sum(horas)

        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
           
           
           
        return nombre, total_horas, clasificacion
           
  
#Mostrar resultados
print("REPORTE SEMANAL DE HORAS\n")

for recurso in matriz_horas:
    nombre, total, clasificacion = calcular_horas(recurso)

    print(f"Recurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print ("_"*30)

        
