"""
Tests unitarios para src.persona.Persona.

Cubren los cuatro metodos heredados de `object` que se sobrescribieron:
__str__, __repr__, __eq__ y __hash__.
"""

import unittest

from src.persona import Persona


class TestPersonaStr(unittest.TestCase):
    def test_str_devuelve_formato_legible(self):
        p = Persona("Ana", 25, "ana@mail.com")
        self.assertEqual(str(p), "Ana (25 años) - ana@mail.com")

    def test_print_usa_str(self):
        p = Persona("Luis", 40, "luis@mail.com")
        self.assertEqual(f"{p}", "Luis (40 años) - luis@mail.com")


class TestPersonaRepr(unittest.TestCase):
    def test_repr_devuelve_formato_reconstructible(self):
        p = Persona("Ana", 25, "ana@mail.com")
        esperado = "Persona(nombre='Ana', edad=25, email='ana@mail.com')"
        self.assertEqual(repr(p), esperado)

    def test_repr_permite_reconstruir_el_objeto(self):
        p = Persona("Ana", 25, "ana@mail.com")
        p_reconstruida = eval(repr(p), {"Persona": Persona})
        self.assertEqual(p, p_reconstruida)


class TestPersonaEq(unittest.TestCase):
    def test_personas_con_mismos_datos_son_iguales(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Ana", 25, "ana@mail.com")
        self.assertEqual(p1, p2)

    def test_personas_con_datos_distintos_no_son_iguales(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Ana", 26, "ana@mail.com")
        self.assertNotEqual(p1, p2)

    def test_comparacion_con_otro_tipo_no_es_igual(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        self.assertNotEqual(p1, "Ana (25 años) - ana@mail.com")
        self.assertNotEqual(p1, 42)

    def test_identidad_no_es_requisito_para_igualdad(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Ana", 25, "ana@mail.com")
        self.assertIsNot(p1, p2)
        self.assertEqual(p1, p2)


class TestPersonaHash(unittest.TestCase):
    def test_hash_es_consistente_con_eq(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Ana", 25, "ana@mail.com")
        self.assertEqual(p1, p2)
        self.assertEqual(hash(p1), hash(p2))

    def test_personas_distintas_pueden_tener_hash_distinto(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Beto", 30, "beto@mail.com")
        self.assertNotEqual(p1, p2)
        self.assertNotEqual(hash(p1), hash(p2))

    def test_persona_es_hasheable_y_usable_en_set(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Ana", 25, "ana@mail.com")  # igual a p1
        p3 = Persona("Beto", 30, "beto@mail.com")

        conjunto = {p1, p2, p3}
        self.assertEqual(len(conjunto), 2)

    def test_persona_como_clave_de_diccionario(self):
        p1 = Persona("Ana", 25, "ana@mail.com")
        p2 = Persona("Ana", 25, "ana@mail.com")  # igual a p1

        diccionario = {p1: "primera carga"}
        diccionario[p2] = "segunda carga"

        self.assertEqual(len(diccionario), 1)
        self.assertEqual(diccionario[p1], "segunda carga")


if __name__ == "__main__":
    unittest.main()
