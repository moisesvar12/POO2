class Plato:
    def __init__(self, id, nombre, precio, categoria_id, activo=True):
        if len(str(nombre)) > 40:
            raise ValueError("El nombre no puede tener más de 40 caracteres.")
        if len(str(precio)) > 12:
            raise ValueError("El precio no puede tener más de 12 dígitos.")
        if len(str(categoria_id)) > 12:
            raise ValueError("El ID de categoría no puede tener más de 12 dígitos.")
        try:
            self.precio = float(precio)
        except Exception:
            raise ValueError("El precio debe ser un número (puede ser decimal).")
        self.id = id
        self.nombre = nombre
        self.categoria_id = categoria_id
        self.activo = activo

    def to_dict(self):
        return vars(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)