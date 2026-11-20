"""
Entidad CuentaBancaria (el "producto" del patrón Builder).

En lugar de un constructor con 8 parámetros, del estilo
    CuentaBancaria("Juan", "30123456", TipoCuenta.CUENTA_CORRIENTE, Moneda.USD,
                   True, True, True, 2_000_000)
-- donde es muy fácil confundir el orden de los True/False -- la cuenta se
arma a partir de un CuentaBancariaBuilder ya configurado.

Los atributos son privados y solo tienen getters (properties): una vez
construida, la cuenta no se puede modificar desde afuera.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from src.model.domain.tipos import Moneda, TipoCuenta

if TYPE_CHECKING:
    from src.model.domain.cuenta_bancaria_builder import CuentaBancariaBuilder


class CuentaBancaria:
    def __init__(self, builder: CuentaBancariaBuilder):
        self._titular = builder.titular
        self._dni = builder.dni
        self._tipo = builder.tipo
        self._moneda = builder.moneda
        self._tarjeta_debito = builder.tarjeta_debito
        self._chequera = builder.chequera
        self._home_banking = builder.home_banking
        self._limite_extraccion = builder.limite_extraccion

    @property
    def titular(self) -> str:
        return self._titular

    @property
    def dni(self) -> str:
        return self._dni

    @property
    def tipo(self) -> TipoCuenta:
        return self._tipo

    @property
    def moneda(self) -> Moneda:
        return self._moneda

    @property
    def tarjeta_debito(self) -> bool:
        return self._tarjeta_debito

    @property
    def chequera(self) -> bool:
        return self._chequera

    @property
    def home_banking(self) -> bool:
        return self._home_banking

    @property
    def limite_extraccion(self) -> float | None:
        """None significa que la cuenta no tiene un límite de extracción configurado."""
        return self._limite_extraccion
