"""Tests unitarios para los services que usan el Logger (LoginService, TransferService, AccountService)."""

import unittest

from src.model.logger import Logger
from src.model.services.account_service import AccountService
from src.model.services.login_service import LoginService
from src.model.services.transfer_service import TransferService


class TestServicesUsanElMismoLogger(unittest.TestCase):
    def setUp(self):
        Logger().limpiar()
        self.login = LoginService()
        self.transfer = TransferService()
        self.account = AccountService(saldo=250_000)

    def test_todos_los_services_usan_la_misma_instancia(self):
        self.assertIs(self.login.logger, self.transfer.logger)
        self.assertIs(self.transfer.logger, self.account.logger)
        self.assertIs(self.account.logger, Logger())

    def test_salida_esperada_de_la_consigna(self):
        self.login.iniciar_sesion("fede")
        self.transfer.transferir(50000)
        self.account.consultar_saldo()
        self.login.cerrar_sesion("fede")

        self.assertEqual(Logger().registros, [
            "[INFO] Usuario fede inició sesión",
            "[INFO] Transferencia realizada por $50000",
            "[INFO] Consulta de saldo realizada",
            "[INFO] Usuario fede cerró sesión",
        ])

    def test_consultar_saldo_devuelve_el_saldo(self):
        self.assertEqual(self.account.consultar_saldo(), 250_000)

    def test_transferencia_con_monto_invalido_no_se_registra(self):
        with self.assertRaises(ValueError):
            self.transfer.transferir(0)
        self.assertEqual(Logger().registros, [])


if __name__ == "__main__":
    unittest.main()
