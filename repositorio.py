import ast

class Repositorio:
    def __init__(self, clases):
        """
        clases: dict mapeando nombre de clase a la clase real
        ej: {"Libro": Libro, "Revista": Revista}
        """
        self.clases = clases

    def guardar(self, lista, fichero):
        """Guardar lista de objetos en fichero de texto legible"""
        with open(fichero, "w", encoding="utf-8") as f:
            f.write(repr([obj.to_dict() for obj in lista]))

    def cargar(self, fichero):
        """Cargar lista de objetos desde fichero"""
        with open(fichero, "r", encoding="utf-8") as f:
            data_list = ast.literal_eval(f.read())

        lista = []
        for d in data_list:
            cls = self.clases[d["_class"]]
            lista.append(cls.from_dict(d))
        return lista

