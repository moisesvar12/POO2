class Ingrediente:
    def __init__(self, id, nombre, stock):
        if len(str(nombre)) > 40:
            raise ValueError("El nombre no puede tener más de 40 caracteres.")
        if len(str(stock)) > 12:
            raise ValueError("El stock no puede tener más de 12 dígitos.")
        if not str(stock).isdigit():
            raise ValueError("El stock debe ser un número entero.")
        self.id = id
        self.nombre = nombre
        self.stock = int(stock)

    def to_dict(self):
        return vars(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)