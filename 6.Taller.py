# 6. Talller registrar reparaciones y calcular costo

valor_hora = 20000
valor_pieza = 50000

inventario =[]

print("="*50)
print("Bienvenido a tu taller,el de confianza y descuentos exoticos")
print("Recuerda ingresar los valores correctos,para evitar inconvenientes")
print("="*50)

while True:
    try:
        options = int(input(" 1) Agregar Vehiculos\n 2) Consultar costo por vehiculo y su complejidad\n 3) Abandonar app\n"))
        if options == 1:
            amount = int(input("¿Cuantos vehiculos deseas registrar?: "))
            for c in range(amount):
                hours = int(input("¿Cuantas horas de trabajo van a ser?: "))
                parts = int(input("¿Cuantas piezas van a ser para cambiar?: "))

                if hours >10 or parts >4:
                    reparation = "Compleja"
                else:
                    reparation = "Simple"

                prom_cost = (valor_hora * hours) + (valor_pieza * parts)
                list_total = {
                    "Horas":hours,
                    "Partes":parts,
                    "Promedio":prom_cost,
                    "Reparacion":reparation
                }
                inventario.append(list_total)
                print("Se han guardado tu informacion.")
        elif options == 2:
            print("="*50)
            for i,item in enumerate(inventario, start=1):
                print(f"{i}) Horas:{item['Horas']}\n Piezas:{item['Partes']}\n Costo promedio:{item['Promedio']:,.0f}\n Tipo de reparacion:{item['Reparacion']}")
                print("="*50)
        else:
            print("Gracias por usar la app")
            break 
    except ValueError:
        print("Solo numeros validos")