lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    operador = input("Ingrese nombre del operador: ")
    if operador != "" and operador.isalpha():
        break
    else:
        print("Ingrese solo letras y sin espacios")

while True:
    print("\n1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del dia")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")

    opcion = input("Opcion: ")

    if not opcion.isdigit():
        print("Ingrese un numero valido")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Opcion fuera de rango")
        continue

    if opcion == 1:
        while True:
            dia = input("Elegir dia (1=Lunes, 2=Martes): ")
            if dia.isdigit() and (dia == "1" or dia == "2"):
                break
            else:
                print("Ingrese 1 o 2")

        while True:
            nombre = input("Nombre del paciente: ")
            if nombre != "" and nombre.isalpha():
                break
            else:
                print("Solo letras")

        if dia == "1":
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Paciente ya tiene turno ese dia")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("No hay turnos disponibles en Lunes")

        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Paciente ya tiene turno ese dia")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("No hay turnos disponibles en Martes")
    elif opcion == 2:
        while True:
            dia = input("Elegir dia (1=Lunes, 2=Martes): ")
            if dia.isdigit() and (dia == "1" or dia == "2"):
                break
            else:
                print("Ingrese 1 o 2")

        while True:
            nombre = input("Nombre del paciente: ")
            if nombre != "" and nombre.isalpha():
                break
            else:
                print("Solo letras")

        encontrado = False

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                encontrado = True
            elif lunes2 == nombre:
                lunes2 = ""
                encontrado = True
            elif lunes3 == nombre:
                lunes3 = ""
                encontrado = True
            elif lunes4 == nombre:
                lunes4 = ""
                encontrado = True

        else:
            if martes1 == nombre:
                martes1 = ""
                encontrado = True
            elif martes2 == nombre:
                martes2 = ""
                encontrado = True
            elif martes3 == nombre:
                martes3 = ""
                encontrado = True

        if encontrado:
            print("Turno cancelado")
        else:
            print("Paciente no encontrado")

    elif opcion == 3:
        while True:
            dia = input("Elegir dia (1=Lunes, 2=Martes): ")
            if dia.isdigit() and (dia == "1" or dia == "2"):
                break
            else:
                print("Ingrese 1 o 2")

        if dia == "1":
            print("\nAgenda Lunes:")
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        else:
            print("\nAgenda Martes:")
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == 4:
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

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("\nResumen:")
        print(f"Lunes - Ocupados: {ocupados_lunes} | Libres: {libres_lunes}")
        print(f"Martes - Ocupados: {ocupados_martes} | Libres: {libres_martes}")

        if ocupados_lunes > ocupados_martes:
            print("Dia con mas turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Dia con mas turnos: Martes")
        else:
            print("Empate en cantidad de turnos")

    elif opcion == 5:
        print("Sistema cerrado")
        break