"""
Capa Controlador: conecta la Vista con el Model. No contiene reglas de
negocio propias -- le pide a cada service que realice su operación y
después le pide a la vista que muestre los registros del Logger.
"""

from src.model.logger import Logger
from src.model.services.account_service import AccountService
from src.model.services.login_service import LoginService
from src.model.services.transfer_service import TransferService
from src.view.consola_view import ConsolaView


class BancoController:
    def __init__(self, view: ConsolaView, login_service: LoginService,
                 transfer_service: TransferService, account_service: AccountService):
        self._view = view
        self._login_service = login_service
        self._transfer_service = transfer_service
        self._account_service = account_service

    def simular_sesion(self, usuario: str, monto_transferencia: int) -> None:
        self._login_service.iniciar_sesion(usuario)
        self._transfer_service.transferir(monto_transferencia)
        self._account_service.consultar_saldo()
        self._login_service.cerrar_sesion(usuario)

    def mostrar_registros(self) -> None:
        self._view.mostrar_registros(Logger().registros)

    def verificar_instancia_unica(self) -> bool:
        loggers = [
            ("LoginService", self._login_service.logger),
            ("TransferService", self._transfer_service.logger),
            ("AccountService", self._account_service.logger),
            ("Logger()", Logger()),
        ]
        self._view.mostrar_instancias([(nombre, id(logger)) for nombre, logger in loggers])

        primero = loggers[0][1]
        misma_instancia = all(logger is primero for _, logger in loggers)
        self._view.mostrar_verificacion(misma_instancia)
        return misma_instancia

    def mostrar_titulo(self, titulo: str) -> None:
        self._view.mostrar_titulo(titulo)
