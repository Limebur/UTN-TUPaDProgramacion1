print("||| BIENVENIDO A LA ARENA |||")

while True:
    nombre = input("Nombre del Gladiador: ")
    if nombre != "" and nombre.isalpha():
        break
    else:
        print("Solo se permiten letras.")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_pesado = 15
daño_enemigo = 12
turno_jugador = True

print("\n|||INICIO DEL COMBATE |||")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige accion:")
    print("1. Ataque Pesado")
    print("2. Rafaga Veloz")
    print("3. Curar")

    while True:
        opcion = input("Opcion: ")
        if not opcion.isdigit():
            print("Ingrese un numero valido.")
        elif int(opcion) < 1 or int(opcion) > 3:
            print("Opcion fuera de rango.")
        else:
            opcion = int(opcion)
            break

    if opcion == 1:
        if vida_enemigo < 20:
            daño = daño_pesado * 1.5
            print("> Golpe Critico")
        else:
            daño = daño_pesado

        vida_enemigo -= daño
        print(f"> Atacaste al enemigo por {daño} puntos de daño")

    elif opcion == 2:
        print("> Inicias una rafaga de golpes")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("> Te curaste 30 puntos de vida")
        else:
            print("> No quedan pociones")

    if vida_enemigo > 0:
        vida_jugador -= daño_enemigo
        print(f"> El enemigo contraataca por {daño_enemigo} puntos")

if vida_jugador > 0:
    print(f"\n||| VICTORIA ||| {nombre} gano, feliz navidad")
else:
    print("\n||| DERROTA ||| Perdiste")