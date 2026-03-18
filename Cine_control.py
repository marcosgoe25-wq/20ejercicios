capacidad = int(input("Ingrese la capacidad total de la sala: "))

total_personas = 0
niños = 0
adultos = 0
adultos_mayores = 0

while total_personas < capacidad : 
    edad = int(input("Ingrese la edad: "))
    if edad < 18: 
        niños += 1
    elif edad < 60:
        adultos += 1
    else: 
        adultos_mayores += 1
        
    total_personas += 1
    
    
    
print("-----RESULTADOS-----")
print("Total de personas: ", total_personas)
print("Niños: ", niños)
print("Adultos: ", adultos)
print("Adultos Mayores: ", adultos_mayores)
if total_personas == capacidad:
    print("La sala esta llena")
else:
    print("La sala no se encuetra llena")
    