factu = []

print("="*45)
print("Bienvenido a tu menu de facturacion")
print("="*45)

while True:
    option=int(input(" 1) Agragar facturas\n 2) Consultar facturas agregada\n 3) Salir...."))
    if option == 1:
        ask = int(input(" Cuantas facturas quieres ingresar..."))
        for a in range(ask):
            client = input("¿Cliente?: ")
            valor = float(input("¿Valor?: "))
            types = input("Tipo de factura (NORMAL/PREMIUN)").lower()
            if types == "normal":
                descount = valor * 0.05
            elif types == "premiun":
                descount = valor * 0.10

            total_with_desc = valor -  descount
            list_factu = {
                'Cliente':client,
                'Valor':valor,
                'Tipos':types,
                'Total con descuento':total_with_desc
            }
            factu.append(list_factu)
            print("Se ha guardado la informacion de manera correcta...")

    elif option == 2:
        print("La factura es la siguiente:")
        for i,item in enumerate(factu, start=1):
            print(f"{i} Cliente:{item['Cliente']} Tipo de factura: {item['Tipos']} Valor:{item['Valor']:,.0f} Total con descuento:{item['Total con descuento']:,.0f}")
    else:
        print("Solo estan permitidas las opciones ingresadas")

