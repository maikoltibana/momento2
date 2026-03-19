def registrar_gasto():
    placa = input("Ingrese la placa del vehículo: ")
    concepto = input("Ingrese el concepto (Gasolina, Peaje, etc.): ")
    valor = float(input("Ingrese el valor del gasto: "))

    gasto = {
        "placa": placa,
        "concepto": concepto,
        "valor": valor
    }

    gasto.append(gasto)

    print(" Gasto registrado correctamente.")