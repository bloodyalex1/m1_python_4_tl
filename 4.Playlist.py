# PlayList
gen =[]


PlayList = True
while PlayList:
    try:
        amount = input(" 1) Para Acceder a sistema de agregacion de genero\n 2) Consultar generos agregados y/o repetidos\n 3) Abandonar sistema...\n")
        if amount == "1":
            ask = int(input(" ¿Cuantos genereos deseas agregar?\n"))
            for i in range(ask):
                amount_ask = input(f"Ingresa cada genero musical\n{i+1}) ")

                if amount_ask in gen:
                    print("Ya se encuentra en la lista")
                else:
                    print("Se ha agreado a la lista")
                    gen.append(amount_ask)

        elif amount == "2":
            print(f"Los generos agregados son...\n {gen}")

        else:
            print("Gracias por usa tu PlayList")
            break
    except ValueError:
        print("Solo se permiten opciones validas")