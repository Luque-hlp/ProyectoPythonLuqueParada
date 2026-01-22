from gastos_manager import agregar_gasto, listar_gastos
from reportes import informe_diario, informe_semanal, informe_mensual
from tabulate import tabulate  # Opcional, pero mejora la visualización


CATEGORIAS_VALIDAS = ["comida", "transporte", "entretenimiento", "salud", "educación", "otros"]

def mostrar_menu():
    print("\n" + "="*40)
    print(" SIMULADOR DE GASTO DIARIO ")
    print("="*40)
    print("1. Registrar nuevo gasto")
    print("2. Listar todos los gastos")
    print("3. Filtrar gastos por categoría")
    print("4. Ver informe diario")
    print("5. Ver informe semanal")
    print("6. Ver informe mensual")
    print("0. Salir")
    print("-"*40)

def pedir_categoria():
    print("\nCategorías sugeridas:", ", ".join(CATEGORIAS_VALIDAS))
    while True:
        cat = input("Ingresa la categoría: ").strip().lower()
        if cat:
            return cat
        print(" La categoría no puede estar vacía.")

def pedir_monto():
    while True:
        try:
            monto = float(input("Ingresa el monto: $"))
            if monto > 0:
                return monto
            else:
                print(" El monto debe ser mayor a 0.")
        except ValueError:
            print(" Ingresa un número válido.")

def mostrar_gastos(gastos):
    if not gastos:
        print("\n No hay gastos que mostrar.")
        return

    tabla = [
        [g["fecha"], g["categoria"].capitalize(), f"${g['monto']:.2f}", g["descripcion"] or "—"]
        for g in gastos
    ]
    print("\n Lista de Gastos:")
    print(tabulate(tabla, headers=["Fecha", "Categoría", "Monto", "Descripción"], tablefmt="grid"))

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            categoria = pedir_categoria()
            monto = pedir_monto()
            desc = input("Descripción (opcional): ").strip()
            agregar_gasto(categoria, monto, desc)

        elif opcion == "2":
            gastos = listar_gastos()
            mostrar_gastos(gastos)

        elif opcion == "3":
            cat = input("Filtrar por categoría: ").strip()
            if cat:
                gastos = listar_gastos(filtro_categoria=cat)
                mostrar_gastos(gastos)
            else:
                print(" Categoría no válida.")

        elif opcion == "4":
            print(informe_diario())

        elif opcion == "5":
            print(informe_semanal())

        elif opcion == "6":
            print(informe_mensual())

        elif opcion == "0":
            print("\n ¡Gracias por usar el Simulador de Gasto Diario!")
            break

        else:
            print("\n Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    main()