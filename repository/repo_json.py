import json
import os

DB_PATH = "data/db.json"

class RepoJSON:
    def __init__(self):
        self.db_path = DB_PATH
        self._init_db()

    def _init_db(self):
        if not os.path.exists(self.db_path):
            data = {
                "clientes": [],
                "platos": [],
                "categorias": [],
                "ingredientes": [],
                "pedidos": []
            }
            self._save(data)

    def _load(self):
        with open(self.db_path, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.db_path, "w") as f:
            json.dump(data, f, indent=4)

    def get_all(self, entidad):
        data = self._load()
        return data.get(entidad, [])

    def save_all(self, entidad, lista):
        data = self._load()
        data[entidad] = lista
        self._save(data)