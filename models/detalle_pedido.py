class DetallePedido:
    def __init__(self, plato_id, cantidad):
        if len(str(cantidad)) > 12:
            raise ValueError("La cantidad no puede tener más de 12 dígitos.")
        if not str(cantidad).isdigit():
            raise ValueError("La cantidad debe ser un número entero.")
        self.plato_id = plato_id
        self.cantidad = int(cantidad)

    def calcular_subtotal(self, precio):
        return self.cantidad * precio

    def to_dict(self):
        return vars(self)

    @classmethod
    def from_dict(cls, data):
        return cls(**data)