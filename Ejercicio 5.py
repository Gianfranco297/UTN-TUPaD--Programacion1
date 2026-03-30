print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")

while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# Estadísticas iniciales
vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_pesado = 15
danio_enemigo = 12
turno_gladiador = True
juego_activo = True

print("=== INICIO DEL COMBATE ===")

# Ciclo de combate
while juego_activo and vida_jugador > 0 and vida_enemigo > 0:

    if turno_gladiador:
        print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        while int(opcion) < 1 or int(opcion) > 3:
            print("Error: Opción fuera de rango.")
            opcion = input("Opción: ")

            while not opcion.isdigit():
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ")

        # Opción 1: Ataque Pesado
        if opcion == "1":
            if vida_enemigo < 20:
                danio_final = danio_pesado * 1.5
                vida_enemigo -= danio_final
                print(f"¡Golpe crítico! Atacaste al enemigo por {danio_final} puntos de daño.")
            else:
                danio_final = danio_pesado
                vida_enemigo -= danio_final
                print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

        # Opción 2: Ráfaga Veloz
        elif opcion == "2":
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        # Opción 3: Curar
        elif opcion == "3":
            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("¡Usaste una poción y recuperaste 30 de vida!")
            else:
                print("¡No quedan pociones!")

        # Si el enemigo sigue vivo, contraataca
        if vida_enemigo > 0:
            turno_gladiador = False
        else:
            juego_activo = False

    else:
        vida_jugador -= danio_enemigo
        print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")

        if vida_jugador > 0:
            print("=== NUEVO TURNO ===")
            turno_gladiador = True
        else:
            juego_activo = False

# Fin del juego
print("\n=== FIN DEL COMBATE ===")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")