# Gimnasio 'ProFit'
print("BIENVENIDO a nuestro gym ProFit")

meu = []
while True:
        try:
            print("Menu")
            ask = input(" 1) Registrar semanas\n 2) Consultar semanas\n 3) Salir...\n")
            if ask == "1":
                weeks_workout = int(input("¿Cuantas semanas quiere?"))
                for i in range(weeks_workout):
                    dailys_workout = int(input("Por cada semana: Ingresa cuantos dias entrenaste: "))

                    if dailys_workout >= 5:
                        points = "+10puntos"
                    elif 3 <= dailys_workout <= 4:
                        points = "+5puntos"
                    else:
                        points = "+2puntos"
                    

                    points_acumulative = {
                        "Points":dailys_workout,
                        "More_points":points
                    }
                    meu.append(points_acumulative)
                    print("Tus dias registrados se han guardado de manera exitoza...\n")

            elif ask == "2":
                for i,item in enumerate(meu, start=1):
                    print(f"{i} Dias:{item['Points']} Puntos:{item['More_points']}")
            else:
                print("Gracias por usar ProFit")
                break
        except ValueError:
            print("Ingresa valores correctos")


