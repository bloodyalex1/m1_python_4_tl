# 10 empresa

inventory = []

while True:
    try:
        options = int(input(" 1) Ingresar a la evualacion\n 2) Consultar ventas ingresadas\n 3) Salir..."))
        if options == 1:
            quantify = int(input("Cuantos empleados van a ingresar sus ventas: "))
            for i in range(quantify):
                name = input("Nombre: ")
                print("Ventas del mes")
                sells1 = int(input("primer venta: "))
                sells2 = int(input("Segunda venta: "))
                sells3 = int(input("Tercera venta: "))
                total_calification = (sells1 + sells2 + sells3) / 3

                if total_calification >= 6:
                    claf = "Ecxelente"
                elif 3 <= total_calification < 6:
                    claf = "Bien"
                else:
                    claf = "Bajo rendimiento"

                total_calification = (sells1 + sells2 + sells3) / 3
                clasification = {
                    "sells1":sells1,
                    "sells2":sells2,
                    "sells3":sells3,
                    "Total":total_calification,
                    "claf":claf
                }
                inventory.append(clasification)
                print("Se han guardado de manera exitosa")

        elif options == 2:
            print("="*50)
            for i,item in enumerate(inventory, start=1):
                print(f"{i}) Empleado: {name}")
                print(f"Primer venta: {item['sells1']}")
                print(f"Segunda venta: {item['sells2']}")
                print(f"Tercera venta: {item['sells3']}")
                print(f"Promedio de ventas por mes: {item['Total']:.2f}")
                print(f"Clasificacion: {item['claf']}")

        else:
            print("Gracias por usar nuestra app")
            break             
    except ValueError:
        print("Solo opciones vaidas")