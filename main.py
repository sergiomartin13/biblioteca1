from libro import Libro
from revista import Revista
from repositorio import Repositorio

clases = {"Libro": Libro, "Revista": Revista}
repo = Repositorio(clases)

# Lista de objetos inicial
lista = [
    Libro("1984", "Orwell"),
    Revista("National Geographic", "235")
]

# Guardar en fichero
repo.guardar(lista, "datos.txt")

# Cargar desde fichero
lista2 = repo.cargar("datos.txt")

# Mostrar objetos
for obj in lista2:
    print(obj)

