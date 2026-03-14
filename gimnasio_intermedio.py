bajo = 0
medio = 0
alto = 0


for i in range(1, 6):
    print("Registro de la persona", i)

    nombre = input("Ingrese el nombre: ")
    dias = int(input("Ingrese los días asistidos en la semana: "))
    minutos = float(input("Ingrese los minutos promedio entrenados por día: "))

    
    if dias < 3:
        compromiso = "Bajo compromiso"
        bajo += 1
    elif dias >= 3 and dias <= 4:
        compromiso = "Compromiso medio"
        medio += 1
    else:
        compromiso = "Compromiso alto"
        alto += 1


    print("\nPersona:", nombre)
    print("Minutos promedio por día:", minutos)
    print("Nivel de compromiso:", compromiso)
    print("-----------------------------")


print("RESUMEN FINAL")
print("Personas con bajo compromiso:", bajo)
print("Personas con compromiso medio:", medio)
print("Personas con compromiso alto:", alto)