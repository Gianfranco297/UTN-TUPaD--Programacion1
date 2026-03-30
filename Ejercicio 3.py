operador = input("Ingrese nombre del operador: ")

while not operador.isalpha():
    print("Error. Ingrese solo letras.")
    operador = input("Ingrese nombre del operador: ")

# Variables de turnos
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("\n1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Error. Ingrese una opción válida del 1 al 5.")
        opcion = input("Opción: ")

    # 1. Reservar turno
    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error. Ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        paciente = input("Ingrese nombre del paciente: ")

        while not paciente.isalpha():
            print("Error. Ingrese solo letras.")
            paciente = input("Ingrese nombre del paciente: ")

        if dia == "1":
            # Verificar repetido
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Error. Ese paciente ya tiene turno en Lunes.")
            else:
                # Guardar en primer lugar libre
                if lunes1 == "":
                    lunes1 = paciente
                    print("Turno reservado en Lunes - Turno 1.")
                elif lunes2 == "":
                    lunes2 = paciente
                    print("Turno reservado en Lunes - Turno 2.")
                elif lunes3 == "":
                    lunes3 = paciente
                    print("Turno reservado en Lunes - Turno 3.")
                elif lunes4 == "":
                    lunes4 = paciente
                    print("Turno reservado en Lunes - Turno 4.")
                else:
                    print("No hay turnos disponibles para Lunes.")

        else:  # Martes
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Error. Ese paciente ya tiene turno en Martes.")
            else:
                if martes1 == "":
                    martes1 = paciente
                    print("Turno reservado en Martes - Turno 1.")
                elif martes2 == "":
                    martes2 = paciente
                    print("Turno reservado en Martes - Turno 2.")
                elif martes3 == "":
                    martes3 = paciente
                    print("Turno reservado en Martes - Turno 3.")
                else:
                    print("No hay turnos disponibles para Martes.")

    # 2. Cancelar turno
    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error. Ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        paciente = input("Ingrese nombre del paciente a cancelar: ")

        while not paciente.isalpha():
            print("Error. Ingrese solo letras.")
            paciente = input("Ingrese nombre del paciente a cancelar: ")

        if dia == "1":
            if lunes1 == paciente:
                lunes1 = ""
                print("Turno cancelado en Lunes.")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Turno cancelado en Lunes.")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Turno cancelado en Lunes.")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Turno cancelado en Lunes.")
            else:
                print("Ese paciente no tiene turno en Lunes.")

        else:  # Martes
            if martes1 == paciente:
                martes1 = ""
                print("Turno cancelado en Martes.")
            elif martes2 == paciente:
                martes2 = ""
                print("Turno cancelado en Martes.")
            elif martes3 == paciente:
                martes3 = ""
                print("Turno cancelado en Martes.")
            else:
                print("Ese paciente no tiene turno en Martes.")

    # 3. Ver agenda del día
    elif opcion == "3":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            print("Error. Ingrese 1 para Lunes o 2 para Martes.")
            dia = input("Elegir día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\nAgenda de Lunes")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")

            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")

            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")

            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")

        else:
            print("\nAgenda de Martes")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")

            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")

            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    # 4. Ver resumen general
    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("\nResumen general")
        print(f"Lunes - Ocupados: {ocupados_lunes} | Disponibles: {disponibles_lunes}")
        print(f"Martes - Ocupados: {ocupados_martes} | Disponibles: {disponibles_martes}")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Hay empate entre Lunes y Martes.")

    # 5. Cerrar sistema
    elif opcion == "5":
        print("Sistema cerrado.")