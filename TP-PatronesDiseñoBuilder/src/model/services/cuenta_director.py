"""
Director del patrón Builder: conoce las "recetas" de las configuraciones de
cuenta que el banco ofrece habitualmente (los ejemplos de la consigna).

El Director no crea la cuenta él mismo: recibe un builder y le va llamando
los pasos en el orden correcto. Así, si mañana cambia lo que incluye una
cuenta "premium", se modifica en un solo lugar.
"""

from src.model.domain.cuenta_bancaria_builder import CuentaBancariaBuilder


class CuentaDirector:
    LIMITE_PREMIUM = 2_000_000

    def construir_cliente_basico(self, builder: CuentaBancariaBuilder) -> CuentaBancariaBuilder:
        """Caja de Ahorro en pesos, con Home Banking y tarjeta de débito."""
        return (builder
                .caja_de_ahorro()
                .en_pesos()
                .con_home_banking()
                .con_tarjeta_debito())

    def construir_cliente_premium(self, builder: CuentaBancariaBuilder) -> CuentaBancariaBuilder:
        """Cuenta Corriente en dólares, con Home Banking, tarjeta de débito,
        chequera y límite de extracción de 2.000.000."""
        return (builder
                .cuenta_corriente()
                .en_dolares()
                .con_home_banking()
                .con_tarjeta_debito()
                .con_chequera()
                .con_limite_extraccion(self.LIMITE_PREMIUM))
