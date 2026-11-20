"""Entidad Pedido: agrupa el estado de un pedido a medida que recorre la
cadena de validación (patrón Chain of Responsibility)."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Pedido:
    id_pedido: str
    cliente_habilitado: bool
    stock_disponible: bool
    pago_aprobado: bool
    precio_final: float
    aprobado: bool | None = None
    handler_rechazo: str | None = None
    motivo_rechazo: str | None = None
    pasos: list[tuple[str, bool, str]] = field(default_factory=list)

    def registrar_paso(self, handler: str, ok: bool, motivo: str) -> None:
        self.pasos.append((handler, ok, motivo))

    def aprobar(self) -> None:
        self.aprobado = True

    def rechazar(self, handler: str, motivo: str) -> None:
        self.aprobado = False
        self.handler_rechazo = handler
        self.motivo_rechazo = motivo
