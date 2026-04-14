while True:
    nombre = input("Ingrese nombre del cliente: ")
    if nombre != "" and nombre.isalpha():
        break
    else:
        print("Ingrese solo letras y sin espacios.")

while True:
    cantidad = input("Ingrese cantidad de productos: ")
    if cantidad.isdigit() and int(cantidad) > 0:
        cantidad = int(cantidad)
        break
    else:
        print("Ingrese un número entero mayor a 0.")

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad + 1):
    while True:
        precio = input(f"Producto {i} - Precio: ")
        if precio.isdigit():
            precio = int(precio)
            break
        else:
            print("Ingrese un número válido.")

    total_sin_descuento += precio

    while True:
        descuento = input("Tiene descuento? (S/N): ").lower()
        if descuento == "s" or descuento == "n":
            break
        else:
            print("Ingrese S o N.")

    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio

    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print("\n--- Resumen de compra ---")
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")