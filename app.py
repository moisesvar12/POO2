from services import pedido_service
from services import plato_service
from services import cliente_service
from services import ingrediente_service
import os

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    print("=== SISTEMA DE RESTAURANTE ===")
    print("1. CRUD Cliente")
    print("2. CRUD Plato")
    print("3. CRUD Pedido")
    print("4. Ver Platos más vendidos")
    print("5. Verificar stock de ingredientes")
    print("6. Filtrar platos por categoría")
    print("7. Salir")

def main():
    while True:
        limpiar_pantalla()
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                cliente_service.menu_cliente()
            elif opcion == "2":
                plato_service.menu_plato()
            elif opcion == "3":
                pedido_service.menu_pedido()
            elif opcion == "4":
                plato_service.platos_mas_vendidos()
            elif opcion == "5":
                ingrediente_service.menu_ingredientes()
            elif opcion == "6":
                plato_service.filtrar_por_categoria()
            elif opcion == "7":
                print("¡Gracias por usar el sistema!")
                break
            else:
                print("Opción inválida. Intente de nuevo.")
        except Exception as e:
            print(f"\n Ocurrió un error: {e}")

        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()
