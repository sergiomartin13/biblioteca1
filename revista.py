from publicacion import Publicacion
class Revista(Publicacion):
    def __init__(self, titulo, numero):
        super().__init__(titulo)
        self.numero = numero

    def tipo(self):
        return "REVISTA"

    def to_dict(self):
        return {"_class": self.__class__.__name__, "titulo": self.titulo, "numero": self.numero}

    @classmethod
    def from_dict(cls, data):
        return cls(data["titulo"], data["numero"])
