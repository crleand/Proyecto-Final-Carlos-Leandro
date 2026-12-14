# ----------------------------------------
# Proyecto Final
# Sistema de Control de Gastos Personales
# ----------------------------------------

def leer_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Debe ingresar un valor mayor que cero.")
        except ValueError:
            print("Dato inválido.")


def leer_decimal_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor >= 0:
                return valor
            else:
                print("No se permiten valores negativos.")
        except ValueError:
            print("Dato inválido.")


# CONFIGURACIÓN INICIAL

while True:
    try:
        presupuesto = float(input("Presupuesto disponible: "))
        if presupuesto > 0:
            break
        else:
            print("El presupuesto debe ser mayor que cero.")
    except ValueError:
        print("Dato inválido.")

dias = leer_entero_positivo("Cantidad de días: ")
cantidad_categorias = leer_entero_positivo("Cantidad de categorías: ")

categorias = []

for i in range(cantidad_categorias):
    nombre = input(f"Nombre categoría {i + 1}: ")
    categorias.append(nombre)

# MATRIZ DE GASTOS

gastos = []

for dia in range(dias):
    fila = []

    print(f"\nDÍA {dia + 1}")

    for categoria in categorias:
        monto = leer_decimal_positivo(f"Gasto en {categoria}: ")
        fila.append(monto)

    gastos.append(fila)

# CÁLCULOS

gasto_total = 0
gastos_categoria = [0] * cantidad_categorias
gastos_dia = [0] * dias

for i in range(dias):
    for j in range(cantidad_categorias):
        gasto_total += gastos[i][j]
        gastos_categoria[j] += gastos[i][j]
        gastos_dia[i] += gastos[i][j]

presupuesto_restante = presupuesto - gasto_total

if presupuesto > 0:
    porcentaje_utilizado = (gasto_total / presupuesto) * 100
else:
    porcentaje_utilizado = 0

promedio_diario = gasto_total / dias

# ANÁLISIS

dia_mayor = gastos_dia.index(max(gastos_dia))
dia_menor = gastos_dia.index(min(gastos_dia))

cat_mayor = gastos_categoria.index(max(gastos_categoria))
cat_menor = gastos_categoria.index(min(gastos_categoria))

dias_superiores_promedio = 0
dias_sin_gastos = 0

for total in gastos_dia:
    if total > promedio_diario:
        dias_superiores_promedio += 1

    if total == 0:
        dias_sin_gastos += 1


# RESUMEN

def mostrar_resumen():
    print("\n===== RESUMEN =====")

    print(f"Gasto total: {gasto_total:.2f}")
    print(f"Presupuesto restante: {presupuesto_restante:.2f}")
    print(f"Porcentaje usado: {porcentaje_utilizado:.2f}%")
    print(f"Promedio diario: {promedio_diario:.2f}")

    if gasto_total > presupuesto:
        print("Presupuesto superado.")
    else:
        print("Presupuesto dentro del límite.")

    print(f"Mayor gasto día: {dia_mayor + 1}")
    print(f"Menor gasto día: {dia_menor + 1}")

    print(f"Categoría mayor gasto: {categorias[cat_mayor]}")
    print(f"Categoría menor gasto: {categorias[cat_menor]}")

    print(f"Días sobre promedio: {dias_superiores_promedio}")
    print(f"Días sin gastos: {dias_sin_gastos}")

    print("\nGastos por categoría")

    for i in range(cantidad_categorias):
        print(f"{categorias[i]}: {gastos_categoria[i]:.2f}")

        if gasto_total > 0:
            porcentaje = (gastos_categoria[i] / gasto_total) * 100

            if porcentaje > 40:
                print("Esta categoría supera el 40% del gasto.")

    print("\nGastos por día")

    for i in range(dias):
        print(f"Día {i + 1}: {gastos_dia[i]:.2f}")


# MENÚ

opcion = 0

while opcion != 4:

    print("\n--- MENÚ ---")
    print("1. Consultar día")
    print("2. Consultar categoría")
    print("3. Mostrar resumen")
    print("4. Salir")

    try:
        opcion = int(input("Opción: "))
    except ValueError:
        opcion = 0

    if opcion == 1:

        dia = int(input("Número de día: "))

        if 1 <= dia <= dias:

            print(f"\nDÍA {dia}")

            for j in range(cantidad_categorias):
                print(categorias[j], gastos[dia - 1][j])

        else:
            print("Día fuera de rango.")

    elif opcion == 2:

        categoria = input("Nombre de categoría: ")

        if categoria in categorias:

            indice = categorias.index(categoria)

            print()

            for i in range(dias):
                print(f"Día {i + 1}: {gastos[i][indice]:.2f}")

        else:
            print("Categoría inexistente.")

    elif opcion == 3:

        mostrar_resumen()
