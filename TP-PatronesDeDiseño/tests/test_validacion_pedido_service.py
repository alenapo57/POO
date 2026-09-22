"""Tests unitarios para src.model.services.validacion_pedido_service (Chain of Responsibility)."""

import unittest

from src.model.domain.pedido import Pedido
from src.model.services.validacion_pedido_service import ValidacionPedidoService


def _pedido_base(**overrides) -> Pedido:
    datos = dict(
        id_pedido="PED-TEST", cliente_habilitado=True, stock_disponible=True,
        pago_aprobado=True, precio_final=10_000,
    )
    datos.update(overrides)
    return Pedido(**datos)


class TestValidacionPedidoService(unittest.TestCase):
    def setUp(self):
        self.service = ValidacionPedidoService()

    def test_pedido_valido_queda_aprobado(self):
        pedido = _pedido_base()
        self.assertTrue(self.service.procesar(pedido))
        self.assertTrue(pedido.aprobado)
        self.assertEqual(
            [nombre for nombre, _, _ in pedido.pasos],
            ["Validar Cliente", "Validar Stock", "Validar Pago"],
        )

    def test_sin_stock_se_detiene_antes_de_validar_pago(self):
        pedido = _pedido_base(stock_disponible=False)
        self.assertFalse(self.service.procesar(pedido))
        self.assertEqual(pedido.handler_rechazo, "Validar Stock")
        self.assertEqual(
            [nombre for nombre, _, _ in pedido.pasos],
            ["Validar Cliente", "Validar Stock"],
        )

    def test_pago_rechazado_detiene_la_cadena_en_pago(self):
        pedido = _pedido_base(pago_aprobado=False)
        self.assertFalse(self.service.procesar(pedido))
        self.assertEqual(pedido.handler_rechazo, "Validar Pago")

    def test_desafio_limite_compra_no_afecta_cadena_estandar(self):
        pedido = _pedido_base(precio_final=800_000)
        self.assertTrue(self.service.procesar(pedido))

    def test_desafio_limite_compra_rechaza_montos_excesivos(self):
        service_con_limite = ValidacionPedidoService(incluir_limite_compra=True)
        pedido = _pedido_base(precio_final=800_000)
        self.assertFalse(service_con_limite.procesar(pedido))
        self.assertEqual(pedido.handler_rechazo, "Validar Límite de Compra")


if __name__ == "__main__":
    unittest.main()
