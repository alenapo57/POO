"""
Capa Vista: única responsable de mostrarle algo al usuario. Ninguna otra
capa hace `print`.
"""

from src.model.domain.cuenta_bancaria import CuentaBancaria
from src.model.utils import formatear_monto


class ConsolaView:
    def mostrar_titulo(self, titulo: str) -> None:
        print("\n" + "=" * 65)
        print(titulo)
        print("=" * 65)

    def mostrar_subtitulo(self, texto: str) -> None:
        print(f"\n> {texto}")

    def mostrar_cuenta(self, cuenta: CuentaBancaria) -> None:
        if cuenta.limite_extraccion is None:
            limite = "Sin límite configurado"
        else:
            limite = formatear_monto(cuenta.limite_extraccion, cuenta.moneda)

        print(f"  Titular:              {cuenta.titular}")
        print(f"  DNI:                  {cuenta.dni}")
        print(f"  Tipo de cuenta:       {cuenta.tipo.value}")
        print(f"  Moneda:               {cuenta.moneda.value}")
        print(f"  Tarjeta de débito:    {self._si_no(cuenta.tarjeta_debito)}")
        print(f"  Chequera:             {self._si_no(cuenta.chequera)}")
        print(f"  Home Banking:         {self._si_no(cuenta.home_banking)}")
        print(f"  Límite de extracción: {limite}")

    def mostrar_error(self, mensaje: str) -> None:
        print(f"  ERROR: no se pudo crear la cuenta. {mensaje}")

    @staticmethod
    def _si_no(valor: bool) -> str:
        return "Sí" if valor else "No"
