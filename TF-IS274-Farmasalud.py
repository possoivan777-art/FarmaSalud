from datetime import datetime


# FUNCION 1: Calcular dias restantes
def calcularDiasRestantes(anio, mes, dia):

    fecha_actual = datetime.now().date()
    fecha_vencimiento = datetime(anio, mes, dia).date()
    dias = (fecha_vencimiento - fecha_actual).days

    return dias


# FUNCION 2: Mostrar inventario
def mostrarInventario(codigo, nombre, lote, stock,
                      venc_anio, venc_mes, venc_dia, costo):

    perdida_vencidos = 0.0
    dinero_en_riesgo = 0.0

    print("\nINVENTARIO DE MEDICAMENTOS")
    print("=" * 93)

    print(f"{'CODIGO':<9}{'MEDICAMENTO':<22}{'LOTE':<9}"
          f"{'STOCK':<8}{'VENCIMIENTO':<15}{'DIAS':<8}{'ESTADO':<15}")

    print("-" * 93)

    for i in range(len(codigo)):

        dias = calcularDiasRestantes(venc_anio[i], venc_mes[i], venc_dia[i])

        if dias < 0:
            estado = "VENCIDO"
            perdida_vencidos = perdida_vencidos + stock[i] * costo[i]

        elif dias <= 90:
            dinero_en_riesgo = dinero_en_riesgo + stock[i] * costo[i]

            if dias <= 30:
                estado = "ALERTA ROJA"
            else:
                estado = "ALERTA AMBAR"

        else:
            estado = "VIGENTE"

        fecha = datetime(venc_anio[i],
                         venc_mes[i],
                         venc_dia[i]).strftime("%d/%m/%Y")

        print(f"{codigo[i]:<9}{nombre[i]:<22}{lote[i]:<9}"
              f"{stock[i]:<8}{fecha:<15}{dias:<8}{estado:<15}")

    print("=" * 93)

    print("Perdida por vencidos: S/ " + str(round(perdida_vencidos, 2)))
    print("Dinero en riesgo: S/ " + str(round(dinero_en_riesgo, 2)))



# FUNCION 3: Registrar nuevo producto
def registrarProducto(codigo, nombre, lote, stock, stock_minimo, venc_anio, venc_mes, venc_dia, costo, precio):

    print("\nREGISTRAR NUEVO PRODUCTO O LOTE")

    cod = input("Codigo del medicamento: ")
    nom = input("Nombre del medicamento: ")
    lot = input("Numero de lote: ")
    stk = int(input("Cantidad disponible: "))
    stk_min = int(input("Stock minimo: "))
    dia = int(input("Dia de vencimiento: "))
    mes = int(input("Mes de vencimiento: "))
    anio = int(input("Anio de vencimiento: "))
    cos = float(input("Costo de compra: S/ "))
    pre = float(input("Precio de venta: S/ "))

    if stk < 0 or stk_min < 0 or cos < 0 or pre < 0:
        print("Error: no se permiten valores negativos.")

    else:
        try:
            dias = calcularDiasRestantes(anio, mes, dia)

            if dias < 0:
                print("Error: el medicamento esta vencido.")

            else:
                codigo.append(cod)
                nombre.append(nom)
                lote.append(lot)
                stock.append(stk)
                stock_minimo.append(stk_min)
                venc_anio.append(anio)
                venc_mes.append(mes)
                venc_dia.append(dia)
                costo.append(cos)
                precio.append(pre)

                print("Producto registrado correctamente.")

        except (ValueError, OverflowError):
            print("Error: la fecha ingresada no existe.")


# FUNCION 4: Registrar venta aplicando FEFO
def registrarVenta(codigo, nombre, lote, stock,
                   venc_anio, venc_mes, venc_dia, precio):

    print("\nREGISTRAR VENTA")

    buscar = input("Ingrese el codigo del medicamento: ")

    indice = -1
    menor_dias = 0
    total_venta = 0.0

    for i in range(len(codigo)):

        if codigo[i] == buscar and stock[i] > 0:

            dias = calcularDiasRestantes(venc_anio[i],
                                         venc_mes[i],
                                         venc_dia[i])

            if dias >= 0:

                if indice == -1 or dias < menor_dias:
                    menor_dias = dias
                    indice = i

    if indice == -1:
        print("No hay medicamentos vigentes disponibles.")

    else:
        print("Medicamento: " + nombre[indice])
        print("Lote seleccionado: " + lote[indice])
        print("Stock disponible: " + str(stock[indice]))
        print("Precio unitario: S/ " + str(precio[indice]))

        cantidad = int(input("Cantidad a vender: "))

        if cantidad <= 0:
            print("Error: cantidad incorrecta.")

        elif cantidad > stock[indice]:
            print("Error: stock insuficiente en el lote.")

        else:
            stock[indice] = stock[indice] - cantidad
            total_venta = cantidad * precio[indice]

            print("Venta realizada correctamente.")
            print("Total a pagar: S/ " + str(round(total_venta, 2)))

    return total_venta


# FUNCION 5: Mostrar alertas de stock minimo
def mostrarStockMinimo(codigo, nombre, lote, stock, stock_minimo, venc_anio, venc_mes, venc_dia):

    contador = 0

    print("\nALERTAS DE STOCK MINIMO")
    print("=" * 60)

    for i in range(len(codigo)):

        dias = calcularDiasRestantes(venc_anio[i], venc_mes[i], venc_dia[i])

        if dias >= 0 and stock[i] <= stock_minimo[i]:

            print("Codigo: " + codigo[i])
            print("Medicamento: " + nombre[i])
            print("Lote: " + lote[i])
            print("Stock actual: " + str(stock[i]))
            print("Stock minimo: " + str(stock_minimo[i]))
            print("Estado: REQUIERE REPOSICION")
            print("-" * 60)

            contador = contador + 1

    if contador == 0:
        print("No existen alertas de stock minimo.")

    print("Total de lotes con alerta: " + str(contador))


# FUNCION 6: Mostrar resumen de ventas
def mostrarResumenVentas(total_ventas_dia, cantidad_ventas):

    print("\nRESUMEN DE VENTAS")
    print("=" * 60)
    print("Cantidad de ventas: " + str(cantidad_ventas))
    print("Total recaudado: S/ " + str(round(total_ventas_dia, 2)))


# FUNCION PRINCIPAL
def menuPrincipal():

    # Datos iniciales
    codigo = ["MED01", "MED01", "MED03", "MED04", "MED05"]

    nombre = ["Paracetamol 500mg", "Paracetamol 500mg",
              "Ibuprofeno 400mg", "Medicamento 4", "Centrum"]

    lote = ["L001", "L002", "L203", "L310", "L205"]

    stock = [15, 20, 15, 50, 30]

    stock_minimo = [10, 10, 10, 20, 20]

    venc_anio = [2026, 2026, 2026, 2027, 2027]

    venc_mes = [12, 12, 1, 4, 5]

    venc_dia = [10, 15, 24, 15, 12]

    costo = [1.50, 2.50, 4.00, 15.00, 8.00]

    precio = [3.00, 3.00, 6.50, 20.00, 10.00]

    total_ventas_dia = 0.0
    cantidad_ventas = 0
    opcion = ""

    while opcion != "5":

        print("\nSISTEMA DE CONTROL - BOTICA FARMASALUD")
        print("Fecha: " + datetime.now().strftime("%d/%m/%Y"))
        print("=" * 60)
        print("1. Ver inventario y alertas de vencimiento")
        print("2. Registrar ingreso de nuevo producto")
        print("3. Registrar venta")
        print("4. Ver alertas de stock minimo y resumen del dia")
        print("5. Salir")

        opcion = input("Seleccione una opcion (1-5): ")

        if opcion == "1":

            mostrarInventario(codigo, nombre, lote, stock, venc_anio, venc_mes, venc_dia, costo)

        elif opcion == "2":

            registrarProducto(codigo, nombre, lote, stock, stock_minimo, venc_anio, venc_mes, venc_dia, costo, precio)

        elif opcion == "3":

            venta = registrarVenta(codigo, nombre, lote, stock, venc_anio, venc_mes, venc_dia, precio)

            if venta > 0:
                total_ventas_dia = total_ventas_dia + venta
                cantidad_ventas = cantidad_ventas + 1

        elif opcion == "4":

            mostrarStockMinimo(codigo, nombre, lote, stock, stock_minimo, venc_anio, venc_mes, venc_dia)
            mostrarResumenVentas(total_ventas_dia, cantidad_ventas)

        elif opcion == "5":

            print("Cerrando el sistema FarmaSalud. Hasta luego!")

        else:

            print("Opcion no valida.")


menuPrincipal()
