class Cliente:
    def __init__(self, id, nombre, telefono, correo):
        if len(str(nombre)) > 40:
            raise ValueError("El nombre no puede tener más de 40 caracteres.")
        if len(str(telefono)) > 12:
            raise ValueError("El teléfono no puede tener más de 12 dígitos.")
        if len(str(correo)) > 40:
            raise ValueError("El correo no puede tener más de 40 caracteres.")
        self.id = id
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def to_dict(self):
        return vars(self)
    
    @classmethod
    def from_dict(cls,data):
        return cls(**data)