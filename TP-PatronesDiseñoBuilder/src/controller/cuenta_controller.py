"""
Capa Controlador: conecta la Vista con el Model. No contiene reglas de
negocio propias -- le pide al builder que construya la cuenta y después le
pide a la vista que muestre el resultado (o el error de validación).
"""

from __future__ import annotations

from src.model.domain.cuenta_bancaria import CuentaBancaria
from src.model.domain.cuenta_bancaria_builder import CuentaBancariaBuilder
from src.view.consola_view import ConsolaView


class CuentaController:
    def __init__(self, view: ConsolaView):
        self._view = view

    def crear_cuenta(self, builder: CuentaBancariaBuilder) -> CuentaBancaria | None:
        try:
            cuenta = builder.build()
        except ValueError as error:
            self._view.mostrar_error(str(error))
            return None
        self._view.mostrar_cuenta(cuenta)
        return cuenta

    def mostrar_titulo(self, titulo: str) -> None:
        self._view.mostrar_titulo(titulo)

    def mostrar_subtitulo(self, texto: str) -> None:
        self._view.mostrar_subtitulo(texto)
