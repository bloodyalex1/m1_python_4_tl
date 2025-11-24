# Logistica-contador de paquetes

inventory = []

normal = 0
express = 0
urgente = 0

default = True
while default:
    try:
        options = int(input(" 1) Agregar paquetes\n 2) Consultar paquetes\n 3) Salir\n"))
        if options == 1:
            amount = int(input(" ¿Cuantos paquetedes quieres ingresar?"))
            for a in range(amount):
                print(f"¿El paquete es?\n (Normal)\n (Express)\n (Urgente)\n {a+1})")
                types = input(">>> ").lower()
                inventory.append(types)
                if types == "normal":
                    normal +=1

                elif types == "express":
                    express +=1

                elif types == "urgente":
                    urgente +=1
                else:
                    print("Tipo no valido")


        elif options == 2:
            print("="*50)
            print(f"Los paquetes Normales que tienes son {normal}")
            print(f"Los paquetes Express que tienes son {express}")
            print(f"Los paquetes urgentes son {urgente}")
            print("="*50)
        else:
            print("Adios")
            break
    except ValueError:
        print("Solo opciones validas")
