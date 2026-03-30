nombre_cliente = input("Cliente: ")

while not nombre_cliente.isalpha():
    print("Error. Ingrese solo letras.")
    nombre_cliente = input("Cliente: ")


# Cantidad de productos
cant_productos = input("Cantidad de productos: ")

while not cant_productos.isdigit() or int(cant_productos) <= 0:
    print("Error. Ingrese un número entero mayor a 0.")
    cant_productos = input("Cantidad de productos: ")

cant_productos = int(cant_productos)


# Inicializar acumuladores
total_sin_descuento = 0
total_con_descuento = 0

# Listas para guardar datos
precios = []
descuentos = []


# Carga de productos
for i in range(cant_productos):

    # Precio
    precio = input(f"Producto {i+1} - Precio: ")
    while not precio.isdigit():
        print("Error. Ingrese un número válido.")
        precio = input(f"Producto {i+1} - Precio: ")
    
    precio = int(precio)

    # Descuento
    descuento = input("Descuento (S/N): ").lower()
    while descuento != "s" and descuento != "n":
        print("Error. Ingrese S o N.")
        descuento = input("Descuento (S/N): ").lower()

    # Guardar datos
    precios.append(precio)
    descuentos.append(descuento)

    # Acumular sin descuento
    total_sin_descuento += precio

    # Aplicar descuento
    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio

    # Acumular con descuento
    total_con_descuento += precio_final


# Mostrar productos
print(f"\nCliente: {nombre_cliente}")
print(f"Cantidad de productos: {cant_productos}\n")

for i in range(cant_productos):
    print(f"Producto {i+1} - Precio: {precios[i]}  Descuento (S/N): {descuentos[i]}")


# Resultados
ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cant_productos

print(f"\nTotal sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")