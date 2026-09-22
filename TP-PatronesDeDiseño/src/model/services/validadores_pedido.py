"""
Implementaciones concretas del patrón Chain of Responsibility: cada
Handler encapsula una única regla de validación de un Pedido.

Viven en `services` porque son comportamiento del sistema (qué campo del
pedido se chequea, contra qué umbral), igual que las estrategias de precio.
"""

from __future__ import annotations

from src.model.domain.handler import Handler
from src.model.domain.pedido import Pedido
from src.model.utils import formatear_precio


class ValidarCliente(Handler):
    def nombre(self) -> str:
        return "Validar Cliente"

    def validar(self, pedido: Pedido) -> tuple[bool, str]:
        if pedido.cliente_habilitado:
            return True, ""
        return False, "El cliente no está habilitado para operar"


class ValidarStock(Handler):
    def nombre(self) -> str:
        return "Validar Stock"

    def validar(self, pedido: Pedido) -> tuple[bool, str]:
        if pedido.stock_disponible:
            return True, ""
        return False, "No hay stock suficiente para completar el pedido"


class ValidarPago(Handler):
    def nombre(self) -> str:
        return "Validar Pago"

    def validar(self, pedido: Pedido) -> tuple[bool, str]:
        if pedido.pago_aprobado:
            return True, ""
        return False, "El pago fue rechazado por la entidad de pago"


# =====================================================================
# DESAFÍO: nuevo validador sin tocar ninguno de los anteriores
# =====================================================================

class ValidarLimiteCompra(Handler):
    """Se agrega como un Handler más de la cadena; ValidarCliente,
    ValidarStock y ValidarPago quedan intactos (principio abierto/cerrado)."""

    LIMITE = 500_000

    def nombre(self) -> str:
        return "Validar Límite de Compra"

    def validar(self, pedido: Pedido) -> tuple[bool, str]:
        if pedido.precio_final <= self.LIMITE:
            return True, ""
        motivo = (
            f"El monto ({formatear_precio(pedido.precio_final)}) supera el límite "
            f"permitido de {formatear_precio(self.LIMITE)}"
        )
        return False, motivo
