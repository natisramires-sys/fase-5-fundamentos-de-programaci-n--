print("* July Natalia Ramirez Bayona *")
print("* Grupo 342 *")
print("* Ingenieria Sistemas *")
print("")
print("")

menu = [
    ["almuerzos", "plato ejecutivo", 19000],
    ["almuerzos", "Plato especial del dia", 22000],
    ["almuerzos", "plato a la carta", 30000],
    ["almuerzos", "plato infantil", 15000],
    ["bebidas", "Gaseosa personal", 5000],
    ["bebidas", "jarra de limonada", 8000],
    ["bebidas", "Botella de agua", 3000]
]

print("*PROMOCION DEL DIA: por compra de dos o mas platos a la carta  recibe un 15% de descuento en toda la compra *")

def aplicar_descuento(total_compra, gasto_plato_carta, umbral):
    if gasto_plato_carta > umbral:
        return total_compra * 0.85, True
    return total_compra, False

umbral = 59999
cliente = 1
ventas_totales = 0
ventas_por_categoria = {}
productos_vendidos = {}

while True:
    print(f"\n========== CLIENTE {cliente} ==========")
    total_cliente = 0
    gasto_plato_carta = 0
    lista_compras = []

    print("\n--- MENÚ DISPONIBLE ---")
    print(" categoria - producto - precio")
    for i, (categoria, producto, precio) in enumerate(menu, start=1):
        print(f"{i}. ({categoria}) - {producto} - ${precio:,}")

    while True:
        try:
            opcion = int(input("\nElija su producto marcando de (1 a 7) o (0) para finalizar: "))

            if opcion == 0:
                break

            if opcion < 1 or opcion > 7:
                print(" Opción inválida")
                continue

            categoria, producto, precio = menu[opcion - 1]
            print(f"\n Producto: {producto}")
            print(f" Precio : ${precio:,.0f}")

            total_cliente += precio
            lista_compras.append((producto, categoria, precio))

            # Suma solo lo gastado en plato a la carta
            if producto.lower() == "plato a la carta":
                gasto_plato_carta += precio

        except ValueError:
            print(" Debe ingresar un número")

    if not lista_compras:
        print("No se registró ninguna compra.")
        continue

    total_final, descuento = aplicar_descuento(total_cliente, gasto_plato_carta, umbral)

    # Prorratea el descuento para el resumen
    factor = total_final / total_cliente if descuento else 1

    for producto, categoria, precio in lista_compras:
        precio_real = precio * factor
        productos_vendidos[producto] = productos_vendidos.get(producto, 0) + 1
        ventas_por_categoria[categoria] = ventas_por_categoria.get(categoria, 0) + precio_real

    print("\n------ RESUMEN CLIENTE ------")
    print(f"Subtotal: ${total_cliente:,.0f}")
    print(f"Gastado en plato a la carta: ${gasto_plato_carta:,.0f}")

    if descuento:
        print(f" Descuento 15% aplicado: -${total_cliente - total_final:,.0f}")
    else:
        print(" No se aplicaron descuentos")

    print(f"Total a pagar: ${total_final:,.0f}")

    ventas_totales += total_final

    decision = input("\n¿Desea atender otro cliente? (1) O (0) Para finalizar: ").lower()
    if decision!= "1":
        break
    cliente += 1

print("\n======== CONSOLIDADO DEL DÍA ========")
print("\n--- Productos vendidos ---")
for producto, cantidad in productos_vendidos.items():
    print(f"{producto}: {cantidad} unidades")

print("\n--- Ventas por categoría ---")
for categoria, total in ventas_por_categoria.items():
    print(f"{categoria}: ${total:,.0f}")

print("\n TOTAL VENTAS DEL DÍA:", f"${ventas_totales:,.0f}")
print("\n Ventas finalizadas")