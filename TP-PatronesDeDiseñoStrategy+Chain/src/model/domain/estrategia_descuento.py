"""
Contrato del patrón Strategy: toda regla que puede modificar el precio de
una Compra debe implementar esta interfaz.

Vive en `domain` (y no en `services`) porque representa un concepto del
modelo -- "una compra puede tener reglas de precio aplicadas" -- sin
conocer los porcentajes ni montos concretos de ninguna regla. Esos
detalles son comportamiento del sistema, y por eso las implementaciones
concretas (ClienteVIP, EnvioExpress, etc.) viven en `services`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.model.domain.compra import Compra


class EstrategiaDescuento(ABC):
    @abstractmethod
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        """Recibe el precio acumulado hasta el momento y devuelve el
        precio luego de aplicar la regla."""

    @abstractmethod
    def describir(self) -> str:
        """Texto legible para mostrar en el detalle de la compra."""
