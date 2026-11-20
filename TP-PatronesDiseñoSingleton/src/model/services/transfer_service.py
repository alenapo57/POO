"""Servicio de transferencias."""

from src.model.logger import Logger


class TransferService:
    def __init__(self):
        # Logger() no crea un logger nuevo: devuelve la única instancia.
        self._logger = Logger()

    @property
    def logger(self) -> Logger:
        return self._logger

    def transferir(self, monto: int) -> None:
        if monto <= 0:
            raise ValueError("El monto a transferir debe ser mayor a 0.")
        self._logger.log(f"Transferencia realizada por ${monto}")
