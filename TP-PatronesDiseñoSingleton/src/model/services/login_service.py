"""Servicio de inicio y cierre de sesión."""

from src.model.logger import Logger


class LoginService:
    def __init__(self):
        # Logger() no crea un logger nuevo: devuelve la única instancia.
        self._logger = Logger()

    @property
    def logger(self) -> Logger:
        return self._logger

    def iniciar_sesion(self, usuario: str) -> None:
        self._logger.log(f"Usuario {usuario} inició sesión")

    def cerrar_sesion(self, usuario: str) -> None:
        self._logger.log(f"Usuario {usuario} cerró sesión")
