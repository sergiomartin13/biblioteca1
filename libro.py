from publicacion import Publicacion

class Libro(Publicacion):
    def __init__(self, titulo, autor):
        super().__init__(titulo)
        self.autor = autor

    def tipo(self):
        return "LIBRO"

    def to_dict(self):
        return {"_class": self.__class__.__name__, "titulo": self.titulo, "autor": self.autor}

    @classmethod
    def from_dict(cls, data):
        return cls(data["titulo"], data["autor"])

