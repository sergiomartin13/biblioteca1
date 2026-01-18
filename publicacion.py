from abc import ABC, abstractmethod

class Publicacion(ABC):
    def __init__(self, titulo):
        self.titulo = titulo

    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def to_dict(self):
        """Devuelve un diccionario con todos los datos necesarios"""
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data):
        """Crea un objeto a partir de un diccionario"""
        pass

    def __str__(self):
        return f"{self.tipo()}: {self.titulo}"

