ARCHIVOS_PEDIDOS= "pedidos.txt"


def pedir_cafe():
    print("\n Elige el café que prefieras: ")
    print("1. Espresso")
    print("2. Capuchino")
    print("3. Latte")
    print("4. Amercano")

    opcion = input("Opcion: ")

    cafes = {
        "1": "Espresso",
        "2": "Capuchino",
        "3": "Latte",
        "4": "Americano"
    }

    if opcion in cafes:
        cafe_elegido = cafes[opcion]
        print("Has pedido un "+ cafe_elegido + ". ¡Preparando tu pedido!")

        with open(ARCHIVOS_PEDIDOS,"a",encoding="utf-8") as archivo:
            archivo.write(cafe_elegido + "\n")
    else: 
        print("La opcion no es valida poo favor intenta de nuevo")