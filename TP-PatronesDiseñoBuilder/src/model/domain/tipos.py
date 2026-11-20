"""
Valores posibles para el tipo de cuenta y la moneda.

Se usan Enums en vez de strings sueltos para que no se pueda crear una
cuenta con un valor inválido (por ejemplo "Caja de Ahoro" mal escrito).
"""

from enum import Enum


class TipoCuenta(Enum):
    CAJA_DE_AHORRO = "Caja de Ahorro"
    CUENTA_CORRIENTE = "Cuenta Corriente"


class Moneda(Enum):
    ARS = "ARS"
    USD = "USD"
