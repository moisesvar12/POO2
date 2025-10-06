from repository.repo_json import RepoJSON
from models.plato import Plato
from utils.validaciones import es_entero, es_numero, no_vacio, solo_letras, validar_plato
from utils.generador_id import generar_id

repo = RepoJSON()

def cargar_platos():
    try:
        return [Plato.from_dict(p) for p in repo.get_all("platos")]
    except Exception as e:
        print(f" Error al cargar platos: {e}")
        return []

def guardar_platos(platos):
    try:
        repo.save_all("platos", [p.to_dict() for p in platos])
    except Exception as e:
        print(f" Error al guardar platos: {e}")

def crear_plato():
    try:
        id = generar_id("platos")
        print(f"ID generado automáticamente: {id}")
        while True:
            nombre = input("Nombre: ")
            precio = input("Precio: ")
            categoria_id = int(input("ID de categoría (solo números enteros): "))
            error = validar_plato(nombre, precio, categoria_id)
            if error:
                print(error)
                print("Por favor, ingrese los datos nuevamente.")
            else:
                activo = input("¿Activo? (s/n): ").lower() == "s"
                plato = Plato(id, nombre, float(precio), categoria_id, activo)
                platos = cargar_platos()
                platos.append(plato)
                guardar_platos(platos)
                print("Plato creado.")
                break
    except Exception as e:
        print(f" Error al crear el plato: {e}")

def listar_platos():
    try:
        platos = cargar_platos()
        print("\n=== Lista de Platos ===")
        for p in platos:
            if not (es_entero(p.id) and no_vacio(p.id)):
                print(f"[ID inválido] {p.id} - {p.nombre} - ${p.precio}")
                continue
            if not no_vacio(p.nombre):
                print(f"[Nombre vacío] {p.id} - {p.nombre} - ${p.precio}")
                continue
            if not (es_numero(p.precio) and no_vacio(p.precio)):
                print(f"[Precio inválido] {p.id} - {p.nombre} - ${p.precio}")
                continue
            estado = "Activo" if p.activo else "Inactivo"
            print(f"{p.id} - {p.nombre} - ${p.precio} - {estado}")
    except Exception as e:
        print(f" Error al listar platos: {e}")

def filtrar_por_categoria():
    try:
        categoria_id = int(input("ID de categoría: ")) 
        platos = cargar_platos()
        filtrados = [p for p in platos if p.categoria_id == categoria_id]
        print("\n=== Platos filtrados ===")
        for p in filtrados:
            print(f"{p.id} - {p.nombre} - ${p.precio}")
    except Exception as e:
        print(f"Error al filtrar platos: {e}")

def platos_mas_vendidos():
    try:
        from services.pedido_service import cargar_pedidos
        platos = cargar_platos()
        pedidos = cargar_pedidos()
        # Contador de ventas por plato_id
        ventas = {}
        for pedido in pedidos:
            for detalle in pedido.detalles:
                ventas[detalle.plato_id] = ventas.get(detalle.plato_id, 0) + detalle.cantidad
        # Emparejar con nombre de plato
        platos_dict = {p.id: p for p in platos}
        ranking = []
        for plato_id, cantidad in ventas.items():
            plato = platos_dict.get(plato_id)
            if plato:
                ranking.append((plato.nombre, cantidad))
        # Añadir platos nunca vendidos (cantidad 0)
        for plato in platos:
            if plato.nombre not in [r[0] for r in ranking]:
                ranking.append((plato.nombre, 0))
        ranking.sort(key=lambda x: x[1], reverse=True)
        print("\n=== Platos más vendidos ===")
        for nombre, cantidad in ranking:
            print(f"{nombre}: {cantidad} vendidos")
    except Exception as e:
        print(f" Error al mostrar platos más vendidos: {e}")

def eliminar_plato():
    try:
        platos = cargar_platos()
        id = input("ID del plato a eliminar: ")
        try:
            id_int = int(id)
        except ValueError:
            print("ID inválido. Debe ser un número entero.")
            return
        nuevos = [p for p in platos if int(p.id) != id_int]
        if len(nuevos) == len(platos):
            print("Plato no encontrado.")
        else:
            guardar_platos(nuevos)
            print("Plato eliminado.")
    except Exception as e:
        print(f"Error al eliminar plato: {e}")

def menu_plato():
    while True:
        try:
            print("\n--- CRUD Plato ---")
            print("1. Crear plato")
            print("2. Listar platos")
            print("3. Filtrar por categoría")
            print("4. Ver platos más vendidos")
            print("5. Eliminar plato")
            print("6. Volver al menú principal")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                crear_plato()
            elif opcion == "2":
                listar_platos()
            elif opcion == "3":
                filtrar_por_categoria()
            elif opcion == "4":
                platos_mas_vendidos()
            elif opcion == "5":
                eliminar_plato()
            elif opcion == "6":
                break
            else:
                print("Opción inválida.")
        except Exception as e:
            print(f" Error en el menú de platos: {e}")
