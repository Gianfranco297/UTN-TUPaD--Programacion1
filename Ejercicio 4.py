energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueo = False

agente = input("Ingrese nombre del agente: ")

while not agente.isalpha():
    print("Error. Ingrese solo letras.")
    agente = input("Ingrese nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueo:

    print("\n===== ESTADO =====")
    print(f"Agente: {agente}")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elija una opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error. Ingrese una opción válida (1-3).")
        opcion = input("Elija una opción: ")

    # OPCIÓN 1: FORZAR CERRADURA
    if opcion == "1":
        forzar_seguidas += 1

        energia -= 20
        tiempo -= 2

        # Regla anti-spam: tercera vez seguida forzando
        if forzar_seguidas == 3:
            alarma = True
            print("La cerradura se trabó por forzar 3 veces seguidas. ¡Alarma activada!")
        else:
            # Si la energía está por debajo de 40, hay riesgo de alarma
            if energia < 40:
                riesgo = input("Riesgo de alarma. Ingrese un número del 1 al 3: ")

                while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                    print("Error. Ingrese un número válido entre 1 y 3.")
                    riesgo = input("Riesgo de alarma. Ingrese un número del 1 al 3: ")

                if riesgo == "3":
                    alarma = True
                    print("Se activó la alarma.")
                else:
                    if not alarma:
                        cerraduras_abiertas += 1
                        print("Abriste 1 cerradura.")
            else:
                if not alarma:
                    cerraduras_abiertas += 1
                    print("Abriste 1 cerradura.")

    # OPCIÓN 2: HACKEAR PANEL
    elif opcion == "2":
        forzar_seguidas = 0
        energia -= 10
        tiempo -= 3

        print("Hackeando panel...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"Paso {paso}/4 - Código parcial: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("El código fue suficiente. Se abrió 1 cerradura automáticamente.")

    # OPCIÓN 3: DESCANSAR
    elif opcion == "3":
        forzar_seguidas = 0
        energia += 15

        if energia > 100:
            energia = 100

        tiempo -= 1

        if alarma:
            energia -= 10
            print("Descansaste, pero la alarma encendida te consumió 10 de energía extra.")

        print("Descanso realizado.")

    # Regla de bloqueo por alarma
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True
        print("El sistema se bloqueó por la alarma con poco tiempo restante.")


print("\n===== FIN DEL JUEGO =====")

if cerraduras_abiertas == 3:
    print("VICTORIA: abriste la bóveda.")
elif bloqueo:
    print("DERROTA: la bóveda quedó bloqueada.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA: te quedaste sin energía o sin tiempo.")