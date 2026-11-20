"""Tests unitarios para src.model.domain.cuenta_bancaria_builder (Builder)."""

import unittest

from src.model.domain.cuenta_bancaria import CuentaBancaria
from src.model.domain.cuenta_bancaria_builder import CuentaBancariaBuilder
from src.model.domain.tipos import Moneda, TipoCuenta


class TestCuentaBancariaBuilder(unittest.TestCase):
    def test_cuenta_minima_usa_los_valores_por_defecto(self):
        cuenta = CuentaBancariaBuilder("Sofía López", "42333444").build()

        self.assertIsInstance(cuenta, CuentaBancaria)
        self.assertEqual(cuenta.titular, "Sofía López")
        self.assertEqual(cuenta.dni, "42333444")
        self.assertEqual(cuenta.tipo, TipoCuenta.CAJA_DE_AHORRO)
        self.assertEqual(cuenta.moneda, Moneda.ARS)
        self.assertFalse(cuenta.tarjeta_debito)
        self.assertFalse(cuenta.chequera)
        self.assertFalse(cuenta.home_banking)
        self.assertIsNone(cuenta.limite_extraccion)

    def test_metodos_encadenados_configuran_todos_los_datos(self):
        cuenta = (CuentaBancariaBuilder("Laura Fernández", "28987654")
                  .cuenta_corriente()
                  .en_dolares()
                  .con_tarjeta_debito()
                  .con_chequera()
                  .con_home_banking()
                  .con_limite_extraccion(2_000_000)
                  .build())

        self.assertEqual(cuenta.tipo, TipoCuenta.CUENTA_CORRIENTE)
        self.assertEqual(cuenta.moneda, Moneda.USD)
        self.assertTrue(cuenta.tarjeta_debito)
        self.assertTrue(cuenta.chequera)
        self.assertTrue(cuenta.home_banking)
        self.assertEqual(cuenta.limite_extraccion, 2_000_000)

    def test_cada_metodo_devuelve_el_mismo_builder(self):
        builder = CuentaBancariaBuilder("Martín Ruiz", "40111222")
        self.assertIs(builder.en_dolares(), builder)
        self.assertIs(builder.con_home_banking(), builder)

    def test_cada_build_crea_una_cuenta_distinta(self):
        builder = CuentaBancariaBuilder("Martín Ruiz", "40111222")
        self.assertIsNot(builder.build(), builder.build())

    def test_la_cuenta_creada_no_se_puede_modificar(self):
        cuenta = CuentaBancariaBuilder("Martín Ruiz", "40111222").build()
        with self.assertRaises(AttributeError):
            cuenta.chequera = True

    def test_titular_vacio_es_invalido(self):
        with self.assertRaises(ValueError):
            CuentaBancariaBuilder("   ", "40111222").build()

    def test_dni_con_letras_es_invalido(self):
        with self.assertRaises(ValueError):
            CuentaBancariaBuilder("Ana Torres", "12AB5678").build()

    def test_dni_con_cantidad_de_digitos_incorrecta_es_invalido(self):
        with self.assertRaises(ValueError):
            CuentaBancariaBuilder("Ana Torres", "123").build()

    def test_chequera_en_caja_de_ahorro_es_invalida(self):
        with self.assertRaises(ValueError):
            CuentaBancariaBuilder("Pedro Díaz", "33444555").caja_de_ahorro().con_chequera().build()

    def test_limite_de_extraccion_no_positivo_es_invalido(self):
        with self.assertRaises(ValueError):
            CuentaBancariaBuilder("Lucas Sosa", "39555666").con_limite_extraccion(0).build()


if __name__ == "__main__":
    unittest.main()
