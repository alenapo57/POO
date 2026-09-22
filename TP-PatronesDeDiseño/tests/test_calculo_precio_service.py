"""Tests unitarios para src.model.services.calculo_precio_service (Strategy)."""

import unittest

from src.model.domain.compra import Compra
from src.model.services.calculo_precio_service import CalculoPrecioService
from src.model.services.estrategias_precio import (
    ClienteVIP,
    DescuentoBlackFriday,
    DescuentoPorCantidad,
    EnvioExpress,
    PromocionPorcentual,
)


class TestCalculoPrecioService(unittest.TestCase):
    def setUp(self):
        self.service = CalculoPrecioService()

    def test_compra_sin_estrategias_no_cambia_el_precio(self):
        compra = Compra(precio_inicial=100_000, cantidad_productos=1)
        self.assertEqual(self.service.calcular(compra), 100_000)

    def test_ejemplo_del_enunciado_combina_varias_estrategias(self):
        # $100.000, VIP (-15%), +10 productos (-10%), promo especial (-5%), envío Express (+$10.000)
        compra = Compra(precio_inicial=100_000, cantidad_productos=12)
        compra.agregar_estrategia(ClienteVIP())
        compra.agregar_estrategia(DescuentoPorCantidad())
        compra.agregar_estrategia(PromocionPorcentual(5, "Promoción especial"))
        compra.agregar_estrategia(EnvioExpress())

        esperado = 100_000 * 0.85 * 0.90 * 0.95 + 10_000
        precio_final = self.service.calcular(compra)

        self.assertAlmostEqual(precio_final, esperado)
        self.assertEqual(compra.precio_final, precio_final)

    def test_registra_un_paso_de_historial_por_estrategia(self):
        compra = Compra(precio_inicial=100_000, cantidad_productos=1)
        compra.agregar_estrategia(ClienteVIP())
        compra.agregar_estrategia(EnvioExpress())

        self.service.calcular(compra)

        self.assertEqual(len(compra.historial), 2)
        self.assertEqual(compra.historial[0][0], "Cliente VIP (-15%)")

    def test_desafio_black_friday_no_modifica_estrategias_existentes(self):
        compra = Compra(precio_inicial=100_000, cantidad_productos=1)
        compra.agregar_estrategia(DescuentoBlackFriday())
        self.assertEqual(self.service.calcular(compra), 75_000)


if __name__ == "__main__":
    unittest.main()
