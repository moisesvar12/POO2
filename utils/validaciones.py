def validar_cliente(nombre, telefono, correo):
    if not no_vacio(nombre) or not solo_letras(nombre):
        return "El nombre debe contener solo letras y no estar vacío."
    repo = RepoJSON()
    clientes = repo.get_all("clientes")
    if not no_vacio(telefono) or not solo_numeros(telefono):
        return "El teléfono debe ser solo números y no estar vacío."
    for c in clientes:
        if str(c.get("telefono")) == str(telefono):
            return f"El teléfono ingresado ya existe y pertenece a: {c.get('nombre')} (ID: {c.get('id')}). No se puede guardar por duplicidad."
    if not no_vacio(correo) or not es_correo(correo):
        return "El correo debe tener formato válido y no estar vacío."
    for c in clientes:
        if str(c.get("correo")) == str(correo):
            return f"El correo ingresado ya existe y pertenece a: {c.get('nombre')} (ID: {c.get('id')}). No se puede guardar por duplicidad."
    return None

def validar_ingrediente(nombre, stock):
    if not no_vacio(nombre) or not solo_letras(nombre):
        return "El nombre debe contener solo letras y no estar vacío."
    if not (es_entero(stock) and no_vacio(stock) and solo_numeros(stock)):
        return "El stock debe ser un número entero, positivo y no vacío."
    return None

def validar_plato(nombre, precio, categoria_id):
    if not no_vacio(nombre) or not solo_letras(nombre):
        return "El nombre debe contener solo letras y no estar vacío."
    if not (es_numero(precio) and no_vacio(precio)):
        return "El precio debe ser un número y no vacío."
    if not (es_entero(categoria_id) and no_vacio(categoria_id)):
        return "El ID de categoría debe ser un número entero y no vacío."
    return None

def validar_pedido(cliente_id, fecha, detalles):
    if not (es_entero(cliente_id) and no_vacio(cliente_id)):
        return "El ID del cliente debe ser un número entero y no vacío."
    if not no_vacio(fecha) or not es_fecha(fecha):
        return "La fecha debe tener formato YYYY-MM-DD y no estar vacía."
    if not detalles or not isinstance(detalles, list):
        return "El pedido debe tener al menos un detalle."
    for d in detalles:
        cantidad = getattr(d, 'cantidad', None)
        if not es_entero(cantidad) or not solo_numeros(cantidad):
            return "La cantidad de cada detalle debe ser un número entero positivo."
    return None

# Validaciones robustas y estrictas
import re
from repository.repo_json import RepoJSON

def no_vacio(valor):
    return valor is not None and str(valor).strip() != ""

def solo_letras(valor):
    # Permite letras, espacios y tildes, pero no números ni símbolos
    return bool(re.fullmatch(r'[A-Za-zÁÉÍÓÚáéíóúÑñ ]+', str(valor)))

def solo_numeros(valor):
    # Solo dígitos, no decimales ni símbolos
    return bool(re.fullmatch(r'\d+', str(valor)))

def es_entero(valor):
    # Solo enteros positivos
    try:
        return int(valor) >= 0 and str(int(valor)) == str(valor)
    except (ValueError, TypeError):
        return False

def es_numero(valor):
    # Permite decimales positivos
    try:
        return float(valor) >= 0
    except (ValueError, TypeError):
        return False

def es_correo(valor):
    # Formato de correo básico
    return bool(re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", str(valor)))

def es_fecha(valor):
    # Formato YYYY-MM-DD y fecha válida
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(valor)):
        return False
    try:
        import datetime
        datetime.datetime.strptime(valor, "%Y-%m-%d")
        return True
    except Exception:
        return False

def telefono_unico(valor):
    repo = RepoJSON()
    clientes = repo.get_all("clientes")
    return not any(str(c.get("telefono")) == str(valor) for c in clientes)

def correo_unico(valor):
    repo = RepoJSON()
    clientes = repo.get_all("clientes")
    return not any(str(c.get("correo")) == str(valor) for c in clientes)

def validar_cliente(nombre, telefono, correo):
    if not no_vacio(nombre) or not solo_letras(nombre):
        return "El nombre debe contener solo letras y no estar vacío."
    if not no_vacio(telefono) or not solo_numeros(telefono) or not telefono_unico(telefono):
        return "El teléfono debe ser solo números, no estar vacío y no repetirse."
    if not no_vacio(correo) or not es_correo(correo) or not correo_unico(correo):
        return "El correo debe tener formato válido, no estar vacío y no repetirse."
    return None

def validar_ingrediente(nombre, stock):
    if not no_vacio(nombre) or not solo_letras(nombre):
        return "El nombre debe contener solo letras y no estar vacío."
    if not es_entero(stock) or not no_vacio(stock):
        return "El stock debe ser un número entero positivo y no vacío."
    return None

def validar_plato(nombre, precio, categoria_id):
    if not no_vacio(nombre) or not solo_letras(nombre):
        return "El nombre debe contener solo letras y no estar vacío."
    if not es_numero(precio) or not no_vacio(precio):
        return "El precio debe ser un número positivo y no vacío."
    if not es_entero(categoria_id) or not no_vacio(categoria_id):
        return "El ID de categoría debe ser un número entero positivo y no vacío."
    return None

def validar_pedido(cliente_id, fecha, detalles):
    if not es_entero(cliente_id) or not no_vacio(cliente_id):
        return "El ID del cliente debe ser un número entero positivo y no vacío."
    if not no_vacio(fecha) or not es_fecha(fecha):
        return "La fecha debe tener formato YYYY-MM-DD y ser válida."
    if not detalles or not isinstance(detalles, list):
        return "El pedido debe tener al menos un detalle."
    for d in detalles:
        cantidad = getattr(d, 'cantidad', None)
        if not es_entero(cantidad) or not no_vacio(cantidad):
            return "La cantidad de cada detalle debe ser un número entero positivo y no vacío."
    return None
