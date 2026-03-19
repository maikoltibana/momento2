def calcular_total():
    total = 0

    for gasto in gasto:
        total += gasto["valor"]

    print(f"💰 Total de gastos: ${total}")