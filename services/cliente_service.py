from repository.repo_json import RepoJSON
from models.cliente import Cliente
from utils.validaciones import es_entero, no_vacio, solo_letras, solo_numeros, telefono_unico, correo_unico, es_correo, validar_cliente
from utils.generador_id import generar_id

repo = RepoJSON()

def cargar_clientes():
    try:
        return [Cliente.from_dict(c) for c in repo.get_all("clientes")]
    except Exception as e:
        print(f"Error al cargar clientes: {e}")
        return []

def guardar_clientes(clientes):
    try:
        repo.save_all("clientes", [c.to_dict() for c in clientes])
    except Exception as e:
        print(f"Error al guardar clientes: {e}")

def crear_cliente():
    try:
        id = generar_id("clientes")
        print(f"ID generado automáticamente: {id}")
        while True:
            nombre = input("Nombre: ")
            telefono = input("Teléfono: ")
            correo = input("Correo: ")
            error = validar_cliente(nombre, telefono, correo)
            if error:
                print(error)
                print("Por favor, ingrese los datos nuevamente.")
            else:
                cliente = Cliente(id, nombre, telefono, correo)
                clientes = cargar_clientes()
                clientes.append(cliente)
                guardar_clientes(clientes)
                print("Cliente creado exitosamente.")
                break
    except Exception as e:
        print(f"Error al crear cliente: {e}")

def listar_clientes():
    try:
        clientes = cargar_clientes()
        print("\n=== Lista de Clientes ===")
        for c in clientes:
            if not (es_entero(c.id) and no_vacio(c.id)):
                print(f"[ID inválido] {c.id} - {c.nombre} - {c.telefono} - {c.correo}")
                continue
            if not no_vacio(c.nombre):
                print(f"[Nombre vacío] {c.id} - {c.nombre} - {c.telefono} - {c.correo}")
                continue
            if not no_vacio(c.telefono):
                print(f"[Teléfono vacío] {c.id} - {c.nombre} - {c.telefono} - {c.correo}")
                continue
            print(f"{c.id} - {c.nombre} - {c.telefono} - {c.correo}")
    except Exception as e:
        print(f"Error al listar clientes: {e}")

def actualizar_cliente():
    try:
        clientes = cargar_clientes()
        id = input("ID del cliente a actualizar: ")
        if not (es_entero(id) and no_vacio(id)):
            print("El ID debe ser un número entero y no vacío.")
            return
        id_int = int(id)
        for c in clientes:
            if int(c.id) == id_int:
                while True:
                    nuevo_nombre = input(f"Nuevo nombre ({c.nombre}): ") or c.nombre
                    nuevo_telefono = input(f"Nuevo teléfono ({c.telefono}): ") or c.telefono
                    nuevo_correo = input(f"Nuevo correo ({c.correo}): ") or c.correo
                    error = validar_cliente(nuevo_nombre, nuevo_telefono, nuevo_correo)
                    if error:
                        print(error)
                        print("Por favor, ingrese los datos nuevamente.")
                    else:
                        c.nombre = nuevo_nombre
                        c.telefono = nuevo_telefono
                        c.correo = nuevo_correo
                        guardar_clientes(clientes)
                        print("Cliente actualizado.")
                        return
        print("Cliente no encontrado.")
    except Exception as e:
        print(f"Error al actualizar cliente: {e}")

def eliminar_cliente():
    try:
        clientes = cargar_clientes()
        id = input("ID del cliente a eliminar: ")
        try:
            id_int = int(id)
        except ValueError:
            print("ID inválido. Debe ser un número entero.")
            return
        nuevos = [c for c in clientes if int(c.id) != id_int]
        if len(nuevos) == len(clientes):
            print("Cliente no encontrado.")
        else:
            guardar_clientes(nuevos)
            print("Cliente eliminado.")
    except Exception as e:
        print(f"Error al eliminar cliente: {e}")

def menu_cliente():
    while True:
        try:
            print("\n--- CRUD Cliente ---")
            print("1. Crear cliente")
            print("2. Listar clientes")
            print("3. Actualizar cliente")
            print("4. Eliminar cliente")
            print("5. Volver al menú principal")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                crear_cliente()
            elif opcion == "2":
                listar_clientes()
            elif opcion == "3":
                actualizar_cliente()
            elif opcion == "4":
                eliminar_cliente()
            elif opcion == "5":
                break
            else:
                print("Opción inválida.")
        except Exception as e:
            print(f"Error en el menú de clientes: {e}")
