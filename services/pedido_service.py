from repository.repo_json import RepoJSON
from models.pedido import Pedido
from models.detalle_pedido import DetallePedido
from models.plato import Plato
from services.ingrediente_service import verificar_stock
from utils.validaciones import es_entero, no_vacio, es_fecha, solo_numeros, validar_pedido
from utils.generador_id import generar_id

repo = RepoJSON()

def cargar_pedidos():
    try:
        return [Pedido.from_dict(p) for p in repo.get_all("pedidos")]
    except Exception as e:
        print(f"❌ Error al cargar pedidos: {e}")
        return []

def guardar_pedidos(pedidos):
    try:
        repo.save_all("pedidos", [p.to_dict() for p in pedidos])
    except Exception as e:
        print(f"❌ Error al guardar pedidos: {e}")

def cargar_platos_dict():
    try:
        platos = repo.get_all("platos")
        return {p["id"]: Plato.from_dict(p) for p in platos}
    except Exception as e:
        print(f"❌ Error al cargar platos: {e}")
        return {}

def crear_pedido():
    try:
        id = generar_id("pedidos")
        print(f"ID generado automáticamente: {id}")
        while True:
            cliente_id = input("ID del cliente (solo números enteros): ")
            fecha = input("Fecha (YYYY-MM-DD): ")
            detalles = []
            platos_dict = cargar_platos_dict()

            while True:
                plato_id = input("ID del plato: ")
                cantidad = input("Cantidad: ")
                if not es_entero(plato_id):
                    print("❌ El ID del plato debe ser un número entero.")
                    continue
                plato_id_int = int(plato_id)
                if not es_entero(cantidad) or not solo_numeros(cantidad):
                    print("❌ Cantidad inválida. Debe ser un número entero positivo.")
                    continue
                cantidad = int(cantidad)
                if plato_id_int not in [int(k) for k in platos_dict.keys()]:
                    print("❌ Plato no encontrado.")
                else:
                    detalles.append(DetallePedido(plato_id_int, cantidad))
                continuar = input("¿Agregar otro plato? (s/n): ").lower()
                if continuar != "s":
                    break

            error = validar_pedido(cliente_id, fecha, detalles)
            if error:
                print(error)
                print("Por favor, ingrese los datos nuevamente.")
            else:
                pedido = Pedido(id, cliente_id, fecha, detalles)
                pedido.calcular_total(platos_dict)
                pedidos = cargar_pedidos()
                pedidos.append(pedido)
                guardar_pedidos(pedidos)
                print(f"✅ Pedido creado. Total: ${pedido.total:.2f}")
                break
    except Exception as e:
        print(f"❌ Error al crear pedido: {e}")

def listar_pedidos():
    try:
        pedidos = cargar_pedidos()
        print("\n=== Lista de Pedidos ===")
        for p in pedidos:
            if not (es_entero(p.id) and no_vacio(p.id)):
                print(f"[ID inválido] {p.id} - Cliente: {p.cliente_id} - Total: ${p.total:.2f}")
                continue
            if not (es_entero(p.cliente_id) and no_vacio(p.cliente_id)):
                print(f"[Cliente ID inválido] {p.id} - Cliente: {p.cliente_id} - Total: ${p.total:.2f}")
                continue
            if not no_vacio(p.fecha):
                print(f"[Fecha vacía] {p.id} - Cliente: {p.cliente_id} - Total: ${p.total:.2f}")
                continue
            print(f"{p.id} - Cliente: {p.cliente_id} - Total: ${p.total:.2f}")
    except Exception as e:
        print(f" Error al listar pedidos: {e}")

def eliminar_pedido():
    try:
        pedidos = cargar_pedidos()
        id = input("ID del pedido a eliminar: ")
        try:
            id_int = int(id)
        except ValueError:
            print("ID inválido. Debe ser un número entero.")
            return
        nuevos = [p for p in pedidos if int(p.id) != id_int]
        if len(nuevos) == len(pedidos):
            print("Pedido no encontrado.")
        else:
            guardar_pedidos(nuevos)
            print("Pedido eliminado.")
    except Exception as e:
        print(f"Error al eliminar pedido: {e}")

def menu_pedido():
    while True:
        try:
            print("\n--- CRUD Pedido ---")
            print("1. Crear pedido")
            print("2. Listar pedidos")
            print("3. Eliminar pedido")
            print("4. Volver al menú principal")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                crear_pedido()
            elif opcion == "2":
                listar_pedidos()
            elif opcion == "3":
                eliminar_pedido()
            elif opcion == "4":
                break
            else:
                print("Opción inválida.")
        except Exception as e:
            print(f" Error en el menú de pedidos: {e}")
