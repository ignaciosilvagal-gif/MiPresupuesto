# MiPresupuesto
# Programa para registrar y controlar los gastos personales.
# Proyecto Integrador - Lógica de Programación

# Aquí se guardan todos los gastos mientras el programa está abierto.
# Cada gasto es un diccionario con descripción, monto y categoría.
gastos = []


def pedir_monto():
    """Pide un monto y repite la pregunta hasta que el usuario escriba un número válido."""
    while True:
        texto = input("Monto del gasto: $")
        try:
            monto = float(texto)
        except ValueError:
            print("Eso no es un número. Intenta de nuevo.")
            continue
        if monto <= 0:
            print("El monto debe ser mayor que cero.")
        else:
            return monto


def registrar_gasto():
    """Pide los datos de un gasto y lo guarda en la lista."""
    descripcion = input("Descripción del gasto: ")
    monto = pedir_monto()
    categoria = input("Categoría (comida, transporte, estudio, otros): ").strip().lower()

    gasto = {"descripcion": descripcion, "monto": monto, "categoria": categoria}
    gastos.append(gasto)
    print("Gasto registrado.")


def mostrar_gastos():
    """Muestra todos los gastos registrados."""
    if len(gastos) == 0:
        print("Todavía no hay gastos registrados.")
        return

    print("\n--- Lista de gastos ---")
    numero = 1
    for gasto in gastos:
        print(f"{numero}. {gasto['descripcion']} | ${gasto['monto']:.2f} | {gasto['categoria']}")
        numero += 1


def calcular_total():
    """Suma todos los montos y devuelve el total."""
    total = 0
    for gasto in gastos:
        total += gasto["monto"]
    return total


def total_por_categoria():
    """Suma los montos de cada categoría y los muestra."""
    if len(gastos) == 0:
        print("Todavía no hay gastos registrados.")
        return

    totales = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        if categoria in totales:
            totales[categoria] += gasto["monto"]
        else:
            totales[categoria] = gasto["monto"]

    print("\n--- Total por categoría ---")
    for categoria in totales:
        print(f"{categoria}: ${totales[categoria]:.2f}")


def mostrar_menu():
    print("\n===== MiPresupuesto =====")
    print("1. Registrar un gasto")
    print("2. Ver todos los gastos")
    print("3. Ver el total gastado")
    print("4. Ver el total por categoría")
    print("5. Salir")


def main():
    opcion = ""
    while opcion != "5":
        mostrar_menu()
        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_gasto()
        elif opcion == "2":
            mostrar_gastos()
        elif opcion == "3":
            print(f"Total gastado: ${calcular_total():.2f}")
        elif opcion == "4":
            total_por_categoria()
        elif opcion == "5":
            print("Hasta pronto.")
        else:
            print("Opción no válida. Elige un número del 1 al 5.")


main()
