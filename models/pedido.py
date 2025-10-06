class Pedido:
    def __init__(self, id, cliente_id, fecha, detalles=None):
        self.id = id
        self.cliente_id = cliente_id
        self.fecha = fecha
        self.detalles = detalles if detalles else []
        self.total = 0.0

    def calcular_total(self, platos_dict):
        self.total = sum(
            detalle.calcular_subtotal(platos_dict[detalle.plato_id].precio)
            for detalle in self.detalles
        )

    def to_dict(self):
        return {
            "id": self.id,
            "cliente_id": self.cliente_id,
            "fecha": self.fecha,
            "detalles": [d.to_dict() for d in self.detalles],
            "total": self.total
        }

    @classmethod
    def from_dict(cls, data):
        from models.detalle_pedido import DetallePedido
        detalles = [DetallePedido.from_dict(d) for d in data["detalles"]]
        pedido = cls(data["id"], data["cliente_id"], data["fecha"], detalles)
        pedido.total = data["total"]
        return pedido