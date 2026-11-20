"""Entidad Compra: agrupa los datos sobre los que operan las estrategias de
precio (patrón Strategy). No contiene ninguna regla de descuento concreta
ni lógica de cálculo -- eso es responsabilidad de `CalculoPrecioService`,
en la capa de services."""

from __future__ import annotations

from src.model.domain.estrategia_descuento import EstrategiaDescuento


class Compra:
    def __init__(self, precio_inicial: float, cantidad_productos: int):
        self.precio_inicial = precio_inicial
        self.cantidad_productos = cantidad_productos
        self.estrategias: list[EstrategiaDescuento] = []
        self.historial: list[tuple[str, float]] = []
        self.precio_final: float | None = None

    def agregar_estrategia(self, estrategia: EstrategiaDescuento) -> Compra:
        """Suma una estrategia más a aplicar. Varias estrategias pueden
        combinarse sobre la misma compra sin que se conozcan entre sí."""
        self.estrategias.append(estrategia)
        return self
