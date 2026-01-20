from menu import mostrar_menu
from pedidos import pedir_cafe
from historial import ver_historial


def main():
    while True:
        #Mostrar el menu del cafe
        mostrar_menu()
        opcion = input("Seleccion una opción: ")
        
        if opcion =="1":
            #pediremos un cafe
            pedir_cafe()
            
        elif opcion == "2":
            ver_historial()
            
        elif opcion == "3":
            print("Muchas gracias por haber tomado nuetros cafés")
            break
        else:
            print("Opcion Invalida, por favor indique una de las opciones sugueridas")

if __name__ == "__main__":
    main()