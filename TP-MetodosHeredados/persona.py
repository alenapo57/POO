class Persona:
    def __init__(self, nombre, edad, email):
        self.nombre = nombre
        self.edad = edad
        self.email = email


p1 = Persona("Ana", 25, "ana@mail.com")
p2 = Persona("Ana", 25, "ana@mail.com")

print(p1)
print(str(p1))
print(repr(p1))
print(p1 == p2)
print(hash(p1))
print(type(p1))
print(dir(p1))