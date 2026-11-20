"""
Patrón Builder: CuentaBancariaBuilder arma una CuentaBancaria paso a paso.

- Los datos obligatorios (titular y DNI) se piden en el constructor del
  builder: sin ellos no tiene sentido una cuenta.
- Todo lo demás es opcional y tiene un valor por defecto (Caja de Ahorro,
  ARS, sin servicios adicionales, sin límite de extracción). Solo se llama
  a los métodos de lo que se quiere cambiar.
- Cada método devuelve `self`, así se pueden encadenar las llamadas:
      CuentaBancariaBuilder("Juan", "30123456").cuenta_corriente().con_chequera().build()
- build() valida que la configuración sea coherente y recién ahí crea la
  CuentaBancaria. Nunca se obtiene una cuenta "a medio armar" o inválida.
"""

from __future__ import annotations

from src.model.domain.cuenta_bancaria import CuentaBancaria
from src.model.domain.tipos import Moneda, TipoCuenta


class CuentaBancariaBuilder:
    def __init__(self, titular: str, dni: str):
        self.titular = titular
        self.dni = dni
        # Valores por defecto
        self.tipo = TipoCuenta.CAJA_DE_AHORRO
        self.moneda = Moneda.ARS
        self.tarjeta_debito = False
        self.chequera = False
        self.home_banking = False
        self.limite_extraccion: float | None = None

    # --- Tipo de cuenta ---

    def caja_de_ahorro(self) -> CuentaBancariaBuilder:
        self.tipo = TipoCuenta.CAJA_DE_AHORRO
        return self

    def cuenta_corriente(self) -> CuentaBancariaBuilder:
        self.tipo = TipoCuenta.CUENTA_CORRIENTE
        return self

    # --- Moneda ---

    def en_pesos(self) -> CuentaBancariaBuilder:
        self.moneda = Moneda.ARS
        return self

    def en_dolares(self) -> CuentaBancariaBuilder:
        self.moneda = Moneda.USD
        return self

    # --- Servicios adicionales ---

    def con_tarjeta_debito(self) -> CuentaBancariaBuilder:
        self.tarjeta_debito = True
        return self

    def con_chequera(self) -> CuentaBancariaBuilder:
        self.chequera = True
        return self

    def con_home_banking(self) -> CuentaBancariaBuilder:
        self.home_banking = True
        return self

    def con_limite_extraccion(self, monto: float) -> CuentaBancariaBuilder:
        self.limite_extraccion = monto
        return self

    # --- Construcción final ---

    def build(self) -> CuentaBancaria:
        self._validar()
        return CuentaBancaria(self)

    def _validar(self) -> None:
        if not self.titular or not self.titular.strip():
            raise ValueError("El nombre del titular es obligatorio.")
        if not self.dni.isdigit() or not 7 <= len(self.dni) <= 8:
            raise ValueError(f"DNI inválido: '{self.dni}'. Debe tener 7 u 8 dígitos.")
        if self.chequera and self.tipo != TipoCuenta.CUENTA_CORRIENTE:
            raise ValueError("La chequera solo está disponible para Cuenta Corriente.")
        if self.limite_extraccion is not None and self.limite_extraccion <= 0:
            raise ValueError("El límite de extracción debe ser mayor a 0.")
