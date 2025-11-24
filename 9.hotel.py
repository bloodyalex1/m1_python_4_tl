# hotel

rooms = []

while True:
    try:
        options = int(input(" 1) Para registar habitaciones\n 2) Consultar habitaciones\n 3) Salir....\n"))
        if options == 1:
            ask1 = int(input("Cuantas habitaciones vas a registrar: "))
            for i in range(ask1):
                ask1 = int(input("Numero de habitacion: "))
                ask2 = input("Se encuentra ocupada la habitacion(SI/NO)").lower()
                
                rooms.append({
                    "Numero":ask1,
                    "Ocupada":ask2 == "si"
                })

        elif options == 2:
            if not rooms:
                print("No hay habitaciones registradas")
                continue
            alone = [r["Numero"] for r in rooms if not r["Ocupada"]]
            full = [r["Numero"] for r in rooms if r["Ocupada"]]

            print(f"Habitaciones libres: {alone}")
            print(f"Habitaciones ocupadas: {full}")
            print(f"totales libres: {len(alone)}")
            print(f"Total ocupadas: {len(full)}")

        else:
            print("Gracias opr usar nuestro sistema adios")
            break

    except ValueError:
        print("Solo opciones validas")