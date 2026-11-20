"""Tests unitarios para src.model.services.cuenta_director (Director del Builder)."""

import unittest

from src.model.domain.cuenta_bancaria_builder import CuentaBancariaBuilder
from src.model.domain.tipos import Moneda, TipoCuenta
from src.model.services.cuenta_director import CuentaDirector


class TestCuentaDirector(unittest.TestCase):
    def setUp(self):
        self.director = CuentaDirector()

    def test_cliente_basico_del_enunciado(self):
        builder = CuentaBancariaBuilder("Federico Gómez", "35123456")
        cuenta = self.director.construir_cliente_basico(builder).build()

        self.assertEqual(cuenta.tipo, TipoCuenta.CAJA_DE_AHORRO)
        self.assertEqual(cuenta.moneda, Moneda.ARS)
        self.assertTrue(cuenta.home_banking)
        self.assertTrue(cuenta.tarjeta_debito)
        self.assertFalse(cuenta.chequera)
        self.assertIsNone(cuenta.limite_extraccion)

    def test_cliente_premium_del_enunciado(self):
        builder = CuentaBancariaBuilder("Laura Fernández", "28987654")
        cuenta = self.director.construir_cliente_premium(builder).build()

        self.assertEqual(cuenta.tipo, TipoCuenta.CUENTA_CORRIENTE)
        self.assertEqual(cuenta.moneda, Moneda.USD)
        self.assertTrue(cuenta.home_banking)
        self.assertTrue(cuenta.tarjeta_debito)
        self.assertTrue(cuenta.chequera)
        self.assertEqual(cuenta.limite_extraccion, 2_000_000)

    def test_el_director_devuelve_el_mismo_builder_que_recibe(self):
        builder = CuentaBancariaBuilder("Federico Gómez", "35123456")
        self.assertIs(self.director.construir_cliente_basico(builder), builder)

    def test_se_puede_seguir_personalizando_despues_del_director(self):
        builder = CuentaBancariaBuilder("Federico Gómez", "35123456")
        cuenta = self.director.construir_cliente_basico(builder).con_limite_extraccion(300_000).build()
        self.assertEqual(cuenta.limite_extraccion, 300_000)


if __name__ == "__main__":
    unittest.main()
