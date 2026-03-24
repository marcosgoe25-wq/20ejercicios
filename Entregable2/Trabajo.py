inventario = []

def agregar_producto():
    print("AGREGAR PRODUCTO")
    
    while True:
        nombre_producto = input("Ingrese el nombre del producto: ")
        if  () != "":
            break
        else:
            print("El nombre no puede estar vacío.")

    while True:
        entrada_precio = input("Ingrese el precio del producto: ")
        if entrada_precio.isdigit():
            precio_producto = int(entrada_precio)
            if precio_producto > 0:
                break
            else:
                print("El precio debe ser mayor a 0.")
        else:
            print("Ingrese un número válido.")

    while True:
        entrada_cantidad = input("Ingrese la cantidad del producto: ")
        if entrada_cantidad.isdigit():
            cantidad_producto = int(entrada_cantidad)
            if cantidad_producto >= 0:
                break
            else:
                print("La cantidad no puede ser negativa.")
        else:
            print("Ingrese un número válido.")

    producto = {
        "nombre": nombre_producto,
        "precio": precio_producto,
        "cantidad": cantidad_producto
    }

    inventario.append(producto)
    print("Producto agregado correctamente.")

def mostrar_inventario():
    print("INVENTARIO")

    if len(inventario) == 0:
        print("El inventario está vacío.")
    else:
        for producto in inventario:
            print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")

def calcular_estadisticas():
    print("ESTADÍSTICAS")

    if len(inventario) == 0:
        print("No hay productos.")
    else:
        valor_total = 0
        cantidad_total = 0

        for producto in inventario:
            valor_total += producto["precio"] * producto["cantidad"]
            cantidad_total += producto["cantidad"]

        print(f"Valor total del inventario: {valor_total}")
        print(f"Cantidad total de productos: {cantidad_total}")

def mostrar_menu():
    print("\nMENÚ")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Calcular estadísticas")
    print("4. Salir")

def ejecutar():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_inventario()
        elif opcion == "3":
            calcular_estadisticas()
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

ejecutar()