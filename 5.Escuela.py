# Registar notas por estudiante

nots = []
print("*"*45)
print("Bienvendio a calculador de promedio de notas")
print("Recueda que las notas deben de estar en el rango de 0.0 a 5.0")
print("*"*45)
while True:
    try:
        options = int(input(" 1) Para Agregar notas\n 2) Consultar estadisticas de notas\n 3) Abandonar sistema\n"))
        if options == 1:
            amount_not = int(input(" ¿Cauntos estudiantes,van a consultar su nota?\n"))
            for a in range(amount_not):
                firts = float(input(" Primera nota: "))
                second = float(input(" Segunda nota: "))
                third = float(input("Tercera nota: "))


                result = (firts + second + third) / 3
                list_nots = {
                    "Primera":firts,
                    "Segunda":second,
                    "Tercera":third,
                    "Promedio":result
                }
                nots.append(list_nots)
                print("Se ha guardado de manera exitosa tus notas.")

                if not (0<= firts <=5) or not (0<= second <=5):
                    print("las notas deben de estar entre 0.0 a 5.0")
                    continue


        elif options == 2:
            for i,item in enumerate(nots, start=1):
                print("="*50)
                if item ['Promedio'] >= 3.0:
                    print(f" {i}) primera: {item['Primera']}\n Segunda: {item['Segunda']}\n Tercera: {item['Tercera']}\n Aprobaste Felicitaciones....\n")
                else:
                    print(f" {i}) primera: {item['Primera']}\n Segunda: {item['Segunda']}\n Tercera: {item['Tercera']}\n Reprobaste....\n")

        else:
            print("Gracias por usar la app promedio de calificaciones")
            break
    except ValueError:
        print("Solo numeros validos")
        