class Persona:
    def __init__(self, nombre, edad, email):
        self.nombre = nombre
        self.edad = edad
        self.email = email

    def __str__(self):
        return f"{self.nombre} ({self.edad} años) - {self.email}"

    def __repr__(self):
        return f"Persona(nombre={self.nombre!r}, edad={self.edad!r}, email={self.email!r})"

    def __eq__(self, other):
        if not isinstance(other, Persona):
            return NotImplemented
        return (self.nombre, self.edad, self.email) == (other.nombre, other.edad, other.email)

    def __hash__(self):
        return hash((self.nombre, self.edad, self.email))


p1 = Persona("Ana", 25, "ana@mail.com")
p2 = Persona("Ana", 25, "ana@mail.com")

print(p1)
print(str(p1))
print(repr(p1))
print(p1 == p2)
print(hash(p1) == hash(p2))
print(type(p1))
print(dir(p1))