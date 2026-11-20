"""
Capa Controlador: conecta la Vista con el Model (domain + services + dao).
No contiene reglas de negocio propias -- solo orquesta: le pide al service
correspondiente que procese los datos y después le pide a la vista que
muestre el resultado.
"""

from __future__ import annotations

from src.model.dao.pedido_dao import PedidoDAO
from src.model.domain.compra import Compra
from src.model.domain.pedido import Pedido
from src.model.services.calculo_precio_service import CalculoPrecioService
from src.model.services.validacion_pedido_service import ValidacionPedidoService
from src.view.consola_view import ConsolaView


class TiendaController:
    def __init__(self, view: ConsolaView, pedido_dao: PedidoDAO):
        self._view = view
        self._pedido_dao = pedido_dao
        self._calculo_precio_service = CalculoPrecioService()

    def calcular_precio_compra(self, compra: Compra) -> float:
        precio_final = self._calculo_precio_service.calcular(compra)
        self._view.mostrar_calculo_compra(compra)
        return precio_final

    def procesar_pedido(self, pedido: Pedido, validacion_service: ValidacionPedidoService) -> bool:
        self._view.mostrar_inicio_pedido(pedido)
        aprobado = validacion_service.procesar(pedido)
        self._pedido_dao.guardar(pedido)
        self._view.mostrar_resultado_pedido(pedido)
        return aprobado

    def mostrar_pedidos_persistidos(self) -> None:
        self._view.mostrar_pedidos_persistidos(self._pedido_dao.listar())

    def mostrar_titulo(self, titulo: str) -> None:
        self._view.mostrar_titulo(titulo)
