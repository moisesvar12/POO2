class Categoria:
    def __init__(self,id,nombre):
        self.id = id
        self.nombre = nombre

    def to_dict(self):
        return vars(self)
    
    @classmethod
    def from_dict(cls,data):
        return cls(**data)