gastos = []

def mostrar_menu():
    print("\n--- MENÚ DE CONTROL DE GASTOS ---")
    print("1. Registrar gasto")
    print("2. Ver total de gastos")
    print("3. Buscar gastos por placa")
    print("4. Salir")

def registrar_gasto():
    pass

def calcular_total():
    pass

def buscar_por_placa():
    pass

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_gasto()
    elif opcion == "2":
        calcular_total()
    elif opcion == "3":
        buscar_por_placa()
    elif opcion == "4":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida, intente nuevamente.")