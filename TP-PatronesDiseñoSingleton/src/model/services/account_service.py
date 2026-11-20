"""Servicio de consultas sobre la cuenta."""

from src.model.logger import Logger


class AccountService:
    def __init__(self, saldo: float):
        self._saldo = saldo
        # Logger() no crea un logger nuevo: devuelve la única instancia.
        self._logger = Logger()

    @property
    def logger(self) -> Logger:
        return self._logger

    def consultar_saldo(self) -> float:
        self._logger.log("Consulta de saldo realizada")
        return self._saldo
