"""
Script de demostración del TP Patrón Singleton, organizado siguiendo la
arquitectura Model - Vista - Controlador.

Se corre desde TP-PatronesDiseñoSingleton/ con:
    python -m src.main
"""

from src.controller.banco_controller import BancoController
from src.model.services.account_service import AccountService
from src.model.services.login_service import LoginService
from src.model.services.transfer_service import TransferService
from src.view.consola_view import ConsolaView


def main() -> None:
    controller = BancoController(
        view=ConsolaView(),
        login_service=LoginService(),
        transfer_service=TransferService(),
        account_service=AccountService(saldo=250_000),
    )

    controller.mostrar_titulo("REGISTRO DE EVENTOS (un único Logger para toda la aplicación)")
    controller.simular_sesion(usuario="fede", monto_transferencia=50000)
    controller.mostrar_registros()

    controller.mostrar_titulo("VERIFICACIÓN: ¿todas las clases usan la misma instancia?")
    controller.verificar_instancia_unica()


if __name__ == "__main__":
    main()
