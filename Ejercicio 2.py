usuario_correcto = "alumno"
clave_correcta = "python123"

acceso = False

# Login con máximo 3 intentos
for intento in range(1, 4):
    usuario = input(f"Intento {intento}/3 - Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas.")

# Si falla 3 veces
if not acceso:
    print("Cuenta bloqueada.")

# Menú si el acceso fue correcto
while acceso:
    print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input("Opción: ")

    while not opcion.isdigit():
        print("Error: ingrese un número válido.")
        opcion = input("Opción: ")

    while int(opcion) < 1 or int(opcion) > 4:
        print("Error: opción fuera de rango.")
        opcion = input("Opción: ")

        while not opcion.isdigit():
            print("Error: ingrese un número válido.")
            opcion = input("Opción: ")

    if opcion == "1":
        print("Inscripto")

    elif opcion == "2":
        nueva_clave = input("Nueva clave: ")

        while len(nueva_clave) < 6:
            print("Error: mínimo 6 caracteres.")
            nueva_clave = input("Nueva clave: ")

        confirmar_clave = input("Confirmar clave: ")

        while confirmar_clave != nueva_clave:
            print("Error: las claves no coinciden.")
            confirmar_clave = input("Confirmar clave: ")

        clave_correcta = nueva_clave
        print("Clave cambiada correctamente.")

    elif opcion == "3":
        print("Seguí adelante, vas mejor de lo que creés.")

    elif opcion == "4":
        print("Saliendo del sistema...")
        acceso = False