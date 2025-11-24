
# 1. Supermercado “DataMarket” — Registrar productos válidos y total


inventory = []

while True:
        try:
            ask = int(input("Cuantos articulos deseas agregar\n"))
            for i in range(ask):
                name = input("Nombre del producto: ")

                ammount = int(input("Cantidad del producto: "))
                cost = int(input("Valor del articulo: "))
                defeated = input("¿Tu articulo esta vencido?(SI/NO): ").lower()
            if defeated == "si":
                print("Tu articulo debido a que se encuentra vencido no sera almancezado en el inventario...")
            else:
                product = {
                "Nombre":name,
                "Cantidad":ammount,
                "Costo":cost
                }
                inventory.append(product)
                save_exit = print("Se ha guardado de manera exitosa tu producto")

                total_cost = (ammount * cost)
                for i,item in enumerate(inventory, start=1):
                    print(f" {i} Nombre: {item['Nombre']}\n Cantidad: {item['Cantidad']}\n Costo: {item['Costo']}\n Costo total: {total_cost}\n")
                    print("="*50)
                
        except ValueError:
            print("Recuerda que solo debes de ingresar numeros...")


    



