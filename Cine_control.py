avilyty = int(input("Enter total capacity of the room: "))

person_total = 0
children = 0
adults = 0
older_adult = 0

while person_total < avilyty : 
    edad = int(input("Ingrese la edad: "))
    if edad < 18: 
        children += 1
    elif edad < 60:
        adults += 1
    else: 
        older_adult += 1
        
    person_total += 1
    
    
    
print("-----RESULTS-----")
print("Total person: ", person_total)
print("Children: ", children)
print("Adultos: ", adults)
print("Older adult: ", older_adult)
if person_total == avilyty:
    print("La sala esta llena")
else:
    print("La sala no se encuetra llena")
    