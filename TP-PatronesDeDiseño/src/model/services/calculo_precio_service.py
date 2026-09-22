"""Servicio que ejecuta el patrón Strategy sobre una Compra: recorre las
estrategias que se le agregaron y calcula el precio final. Es la única
clase que "sabe" cómo combinar estrategias -- Compra solo guarda los
datos y la lista de reglas a aplicar."""

from __future__ import annotations

from src.model.domain.compra import Compra


class CalculoPrecioService:
    def calcular(self, compra: Compra) -> float:
        precio = compra.precio_inicial
        historial: list[tuple[str, float]] = []
        for estrategia in compra.estrategias:
            precio = estrategia.aplicar(compra, precio)
            historial.append((estrategia.describir(), precio))
        compra.historial = historial
        compra.precio_final = precio
        return precio
