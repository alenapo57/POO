## Clase Animal
class Animal:

    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie

    def setNombre(self, nombre):
        self.nombre = nombre

    def setEspecie(self, especie):
        self.especie = especie


## Instancia 1
animal1 = Animal("Tobi", "Perro")

animal1.setNombre("Max")
animal1.setEspecie("Lobo")

## Instancia 2
animal2 = Animal("Tomy", "Gato")

animal2.setNombre("Luna")
animal2.setEspecie("Conejo")