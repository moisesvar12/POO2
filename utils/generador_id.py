
import os
from repository.repo_json import RepoJSON

def generar_id(entidad):
    """
    Genera un ID entero autoincremental único para la entidad dada ('clientes', 'platos', 'ingredientes', 'pedidos').
    Busca el máximo ID actual en db.json y retorna el siguiente disponible.
    """
    repo = RepoJSON()
    items = repo.get_all(entidad)
    ids = [int(item.get('id', 0)) for item in items if 'id' in item]
    max_id = max(ids) if ids else 0
    return max_id + 1
