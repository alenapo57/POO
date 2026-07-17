"""
Script de demostracion del TP: Metodos heredados de `object`.

Muestra el comportamiento de Persona (con los metodos sobrescritos)
usando la clase importada desde src/persona.py.
"""

from src.persona import Persona


def main():
    p1 = Persona("Ana", 25, "ana@mail.com")
    p2 = Persona("Ana", 25, "ana@mail.com")

    print(p1)
    print(str(p1))
    print(repr(p1))
    print(p1 == p2)
    print(hash(p1) == hash(p2))
    print(type(p1))
    print(dir(p1))


if __name__ == "__main__":
    main()
