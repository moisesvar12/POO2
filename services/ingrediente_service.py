from repository.repo_json import RepoJSON
from models.ingrediente import Ingrediente
from utils.validaciones import es_entero, no_vacio, solo_letras, solo_numeros, validar_ingrediente
from utils.generador_id import generar_id

repo = RepoJSON()
def crear_ingrediente():
    try:
        id = generar_id("ingredientes")
        print(f"ID generado automáticamente: {id}")
        while True:
            nombre = input("Nombre: ")
            stock = input("Stock: ")
            error = validar_ingrediente(nombre, stock)
            if error:
                print(error)
                print("Por favor, ingrese los datos nuevamente.")
            else:
                ingrediente = Ingrediente(id, nombre, int(stock))
                ingredientes = cargar_ingredientes()
                ingredientes.append(ingrediente)
                guardar_ingredientes(ingredientes)
                print("Ingrediente creado.")
                break
    except Exception as e:
        print(f" Error al crear el ingrediente: {e}")
        return
def cargar_ingredientes():
    try:
        return [Ingrediente.from_dict(i) for i in repo.get_all("ingredientes")]
    except Exception as e:
        print(f" Error al cargar ingredientes: {e}")
        return []

def guardar_ingredientes(ingredientes):
    try:
        repo.save_all("ingredientes", [i.to_dict() for i in ingredientes])
    except Exception as e:
        print(f" Error al guardar ingredientes: {e}")

def verificar_stock():
    try:
        ingredientes = cargar_ingredientes()
        print("\n=== Stock de Ingredientes ===")
        for i in ingredientes:
            if not (es_entero(i.id) and no_vacio(i.id)):
                print(f"[ID inválido] {i.id} - {i.nombre} - Stock: {i.stock}")
                continue
            if not no_vacio(i.nombre):
                print(f"[Nombre vacío] {i.id} - {i.nombre} - Stock: {i.stock}")
                continue
            if not (es_entero(i.stock) and no_vacio(i.stock)):
                print(f"[Stock inválido] {i.id} - {i.nombre} - Stock: {i.stock}")
                continue
            estado = "Disponible" if i.stock > 0 else "Agotado"
            print(f"{i.id} - {i.nombre} - Stock: {i.stock} - {estado}")
    except Exception as e:
        print(f"el stock esta agotado:{e}")
def eliminar_ingrediente():
    try:
        ingredientes = cargar_ingredientes()
        id = input("ID del ingrediente a eliminar: ")
        try:
            id_int = int(id)
        except ValueError:
            print("ID inválido. Debe ser un número entero.")
            return
        nuevos = [i for i in ingredientes if int(i.id) != id_int]
        if len(nuevos) == len(ingredientes):
            print("Ingrediente no encontrado.")
        else:
            guardar_ingredientes(nuevos)
            print("Ingrediente eliminado.")
    except Exception as e:
        print(f"Error al eliminar ingrediente: {e}")

def menu_ingredientes():
    while True:
        print("\n=== Menú Ingredientes ===")
        print("1. Crear Ingrediente")
        print("2. Verificar Stock de Ingredientes")
        print("3. Eliminar Ingrediente")
        print("4. Volver al menú principal")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_ingrediente()
        elif opcion == "2":
            verificar_stock()
        elif opcion == "3":
            eliminar_ingrediente()
        elif opcion == "4":
            break
        else:
            print("Opción inválida. Intente de nuevo.")