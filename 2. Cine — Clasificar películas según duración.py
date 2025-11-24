# 2. Cine — Clasificar películas según duración
inventory = []

while True:
        try:
            print("Bienvenido a tu cine,valorador de duracion")
            options = input(" 1) Para ejecutar el calculo de cine\n 2) Mostrar resultados\n 3) Abandonar sistema\n")
            if options == "1":
                ask_1 = int(input(" ¿Cuantas peliculas hay?\n"))
                for i in range(ask_1):
                    ask_2 = int(input(" ¿Cuanto dura la pelicula?\n"))

                    if ask_2 <100:
                        clasification = "Corta"
                    elif  100 <= ask_2 < 150:
                        clasification = "Mediana"
                    else:
                        clasification = "Larga"

                    time = {
                        "Time":ask_2,
                        "Duration":clasification
                    }
                    inventory.append(time)
                    print("Se ha guardado de manera extiosa tus peliculas")
                    
            elif options == "2":
                for i,item in enumerate(inventory, start=1):
                    print(f"{i}) {item['Time']} min- {item['Duration']}") 
            else:
                print("Gracias por Usar la app")
                break
        except ValueError:
            print("Solo se permiten numeros... ")