energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

forzar_seguidas = 0

while True:
    agente = input("Nombre del agente: ")
    if agente != "" and agente.isalpha():
        break
    else:
        print("Ingrese solo letras")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma. DERROTA")
        break

    print("\n||| ESTADO |||")
    print(f"Energia: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {'ON' if alarma else 'OFF'}")

    print("\n1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opcion: ")

    if not opcion.isdigit():
        print("Ingrese un numero valido")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 3:
        print("Opcion fuera de rango")
        continue

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidas += 1

        if forzar_seguidas == 3:
            alarma = True
            print("La cerradura se trabo. Alarma activada")
            forzar_seguidas = 0
            continue

        if energia < 40:
            while True:
                riesgo = input("Riesgo de alarma (1-3): ")
                if riesgo.isdigit() and riesgo in ["1", "2", "3"]:
                    riesgo = int(riesgo)
                    break
                else:
                    print("Ingrese un numero entre 1 y 3")

            if riesgo == 3:
                alarma = True
                print("Alarma activada")

        if not alarma:
            cerraduras_abiertas += 1
            print("Cerradura abierta")

    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzar_seguidas = 0

        print("Hackeando...")
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Codigo completo. Se abrio una cerradura")

    elif opcion == 3:
        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        forzar_seguidas = 0

        if alarma:
            energia -= 10
            print("Descanso afectado por alarma (-10 energia extra)")

        print("Recuperaste energia")

if cerraduras_abiertas == 3:
    print(f"\n|||VICTORIA||| Felicidades {agente}, abriste la boveda")
elif energia <= 0 or tiempo <= 0:
    print("\n|||DERROTA||| Te quedaste sin recursos lol")