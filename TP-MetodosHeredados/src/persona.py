"""
Modelo de dominio: Persona.

Implementa los metodos heredados de `object` (__str__, __repr__, __eq__,
__hash__) para que las instancias se comparen e impriman por contenido
en lugar de por identidad de memoria.
"""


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
