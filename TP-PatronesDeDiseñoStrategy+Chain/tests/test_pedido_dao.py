"""Tests unitarios para src.model.dao.pedido_dao."""

import unittest

from src.model.dao.pedido_dao import PedidoDAOMemoria
from src.model.domain.pedido import Pedido


class TestPedidoDAOMemoria(unittest.TestCase):
    def setUp(self):
        self.dao = PedidoDAOMemoria()

    def test_guardar_y_buscar_por_id(self):
        pedido = Pedido("PED-1", True, True, True, 1000)
        self.dao.guardar(pedido)
        self.assertIs(self.dao.buscar_por_id("PED-1"), pedido)

    def test_buscar_por_id_inexistente_devuelve_none(self):
        self.assertIsNone(self.dao.buscar_por_id("NO-EXISTE"))

    def test_listar_devuelve_todos_los_guardados(self):
        p1 = Pedido("PED-1", True, True, True, 1000)
        p2 = Pedido("PED-2", True, True, True, 2000)
        self.dao.guardar(p1)
        self.dao.guardar(p2)
        ids = {p.id_pedido for p in self.dao.listar()}
        self.assertEqual(ids, {"PED-1", "PED-2"})

    def test_guardar_el_mismo_id_sobrescribe(self):
        p1 = Pedido("PED-1", True, True, True, 1000)
        p1_actualizado = Pedido("PED-1", True, True, True, 5000)
        self.dao.guardar(p1)
        self.dao.guardar(p1_actualizado)
        self.assertEqual(len(self.dao.listar()), 1)
        self.assertEqual(self.dao.buscar_por_id("PED-1").precio_final, 5000)


if __name__ == "__main__":
    unittest.main()
