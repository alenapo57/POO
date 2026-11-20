"""
Capa DAO: responsable de la persistencia de los Pedidos ya procesados.

Se define como una interfaz (`PedidoDAO`) más una implementación en
memoria (`PedidoDAOMemoria`). El Controlador y los Services solo conocen
la interfaz, nunca el detalle de almacenamiento -- en un sistema real esa
misma interfaz podría implementarse contra una base de datos o un archivo
sin que el resto del código se entere.

¿Por qué en memoria y no contra un archivo/base de datos real? Sí, porque
la consigna del TP no pide persistencia entre ejecuciones, y agregar E/S a
disco (rutas, formato, limpieza de archivos) complicaría poder correr la
demo y los tests en cualquier entorno sin efectos secundarios. La interfaz
igual queda lista para reemplazar esta implementación por una real sin
tocar el resto del sistema.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.model.domain.pedido import Pedido


class PedidoDAO(ABC):
    @abstractmethod
    def guardar(self, pedido: Pedido) -> None:
        ...

    @abstractmethod
    def buscar_por_id(self, id_pedido: str) -> Pedido | None:
        ...

    @abstractmethod
    def listar(self) -> list[Pedido]:
        ...


class PedidoDAOMemoria(PedidoDAO):
    def __init__(self) -> None:
        self._pedidos: dict[str, Pedido] = {}

    def guardar(self, pedido: Pedido) -> None:
        self._pedidos[pedido.id_pedido] = pedido

    def buscar_por_id(self, id_pedido: str) -> Pedido | None:
        return self._pedidos.get(id_pedido)

    def listar(self) -> list[Pedido]:
        return list(self._pedidos.values())
