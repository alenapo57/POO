"""
Implementaciones concretas del patrón Strategy: cada clase encapsula una
única regla de negocio para el cálculo del precio final de una Compra.

Viven en `services` (y no en `domain`) porque son "comportamiento del
sistema": la lógica y los números concretos de cada regla (15% VIP,
+$10.000 de envío Express, etc.).
"""

from __future__ import annotations

from src.model.domain.compra import Compra
from src.model.domain.estrategia_descuento import EstrategiaDescuento


# --- Según tipo de cliente ---

class ClienteComun(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual

    def describir(self) -> str:
        return "Cliente Común (0%)"


class ClientePremium(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual * 0.90

    def describir(self) -> str:
        return "Cliente Premium (-10%)"


class ClienteVIP(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual * 0.85

    def describir(self) -> str:
        return "Cliente VIP (-15%)"


# --- Según cantidad de productos ---

class DescuentoPorCantidad(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        if compra.cantidad_productos > 10:
            return precio_actual * 0.90
        if compra.cantidad_productos > 5:
            return precio_actual * 0.95
        return precio_actual

    def describir(self) -> str:
        return "Descuento por cantidad"


# --- Envío ---

class EnvioRetiroSucursal(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual + 0

    def describir(self) -> str:
        return "Envío: Retiro en sucursal (+$0)"


class EnvioNormal(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual + 5000

    def describir(self) -> str:
        return "Envío: Normal (+$5.000)"


class EnvioExpress(EstrategiaDescuento):
    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual + 10000

    def describir(self) -> str:
        return "Envío: Express (+$10.000)"


# --- Promociones especiales ---
# Parametrizable para no tener que crear una clase nueva por cada promoción
# porcentual (ej: "10% adicional", "5% de bienvenida", etc.)

class PromocionPorcentual(EstrategiaDescuento):
    def __init__(self, porcentaje: float, nombre: str = "Promoción especial"):
        self.porcentaje = porcentaje
        self.nombre = nombre

    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual * (1 - self.porcentaje / 100)

    def describir(self) -> str:
        return f"{self.nombre} (-{self.porcentaje}%)"


# =====================================================================
# DESAFÍO: nueva estrategia sin tocar ninguna de las anteriores
# =====================================================================

class DescuentoBlackFriday(EstrategiaDescuento):
    """Se agrega como una estrategia más: ninguna clase existente
    necesitó modificarse para incorporarla (principio abierto/cerrado)."""

    def aplicar(self, compra: Compra, precio_actual: float) -> float:
        return precio_actual * 0.75

    def describir(self) -> str:
        return "Promoción Black Friday (-25%)"
