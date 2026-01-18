from libro import Libro
from revista import  Revista
from repositorio import Repositorio

clases = {"Libro": Libro, "Revista": Revista}
repo = Repositorio(clases)

# Preparar datos de prueba
lista = [
    Libro("1984", "Orwell"),
    Revista("National Geographic", "235")
]

# Guardar y recargar
repo.guardar(lista, "datos_test.txt")
lista2 = repo.cargar("datos_test.txt")

# Tests básicos
assert len(lista2) == 2, "No se han cargado todos los objetos"
assert lista2[0].tipo() == "LIBRO", "El primer objeto no es un libro"
assert lista2[1].tipo() == "REVISTA", "El segundo objeto no es una revista"
assert lista2[0].titulo == "1984", "Título incorrecto del libro"
assert lista2[1].numero == "235", "Número incorrecto de la revista"

print("✔ Todos los tests pasaron correctamente")

