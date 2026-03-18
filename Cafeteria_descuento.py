total_dia = 0

while True:
    print("--- CAFETERÍA ---")
    print("1. Café ($4000)")
    print("2. Capuchino ($7000)")
    print("3. Pastel ($6000)")
    print("4. Terminar pedido")

    total_cliente = 0

    while True:
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cantidad = int(input("¿Cuántos cafés?: "))
            total_cliente += 4000 * cantidad

        elif opcion == "2":
            cantidad = int(input("¿Cuántos capuchinos?: "))
            total_cliente += 7000 * cantidad

        elif opcion == "3":
            cantidad = int(input("¿Cuántos pasteles?: "))
            total_cliente += 6000 * cantidad

        elif opcion == "4":
            break

        else:
            print("Opción no válida")

    if total_cliente > 20000:
        descuento = total_cliente * 0.10
        total_cliente -= descuento
        print(f"Descuento aplicado: ${descuento}")

    print(f"Total a pagar por cliente: ${total_cliente}")

    total_dia += total_cliente

    continuar = input("¿Atender otro cliente? (si/no): ").lower()
    if continuar != "si":
        break

print(f"Total acumulado del día: ${total_dia}")