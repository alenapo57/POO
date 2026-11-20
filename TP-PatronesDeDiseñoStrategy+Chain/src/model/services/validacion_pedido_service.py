"""Servicio que arma la cadena de validación (patrón Chain of
Responsibility) y la ejecuta sobre un Pedido. El Controlador solo le pide
"procesá este pedido"; no conoce el orden ni los Handlers concretos que
la componen."""

from __future__ import annotations

from src.model.domain.handler import Handler
from src.model.domain.pedido import Pedido
from src.model.services.validadores_pedido import (
    ValidarCliente,
    ValidarLimiteCompra,
    ValidarPago,
    ValidarStock,
)


class ValidacionPedidoService:
    def __init__(self, incluir_limite_compra: bool = False):
        self._cadena = self._construir_cadena(incluir_limite_compra)

    def _construir_cadena(self, incluir_limite_compra: bool) -> Handler:
        validar_cliente = ValidarCliente()
        validar_stock = ValidarStock()
        validar_pago = ValidarPago()
        validar_cliente.set_siguiente(validar_stock).set_siguiente(validar_pago)
        if incluir_limite_compra:
            validar_pago.set_siguiente(ValidarLimiteCompra())
        return validar_cliente

    def procesar(self, pedido: Pedido) -> bool:
        aprobado = self._cadena.manejar(pedido)
        if aprobado:
            pedido.aprobar()
        return aprobado
