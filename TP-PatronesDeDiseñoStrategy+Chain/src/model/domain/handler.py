"""
Contrato del patrón Chain of Responsibility: cada eslabón de la cadena de
validación de un Pedido implementa esta interfaz.

Al igual que EstrategiaDescuento, vive en `domain` porque modela la
estructura genérica "un control que valida y opcionalmente delega al
siguiente", sin conocer ninguna regla de negocio concreta (eso vive en
los validadores de `services`).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.model.domain.pedido import Pedido


class Handler(ABC):
    def __init__(self) -> None:
        self._siguiente: Handler | None = None

    def set_siguiente(self, siguiente: Handler) -> Handler:
        self._siguiente = siguiente
        return siguiente

    def manejar(self, pedido: Pedido) -> bool:
        ok, motivo = self.validar(pedido)
        pedido.registrar_paso(self.nombre(), ok, motivo)
        if not ok:
            pedido.rechazar(self.nombre(), motivo)
            return False
        if self._siguiente is not None:
            return self._siguiente.manejar(pedido)
        return True

    @abstractmethod
    def validar(self, pedido: Pedido) -> tuple[bool, str]:
        """Devuelve (True, "") si el pedido pasa el control, o
        (False, motivo) si debe rechazarse."""

    @abstractmethod
    def nombre(self) -> str:
        ...
