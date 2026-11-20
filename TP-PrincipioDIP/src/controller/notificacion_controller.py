"""
Capa Controlador: conecta la Vista con el Model. No contiene reglas de
negocio propias -- le pide al NotificacionService que envíe el mensaje y
después le pide a la vista que muestre el resultado.

El controlador tampoco sabe por qué canal sale la notificación: recibe un
NotificacionService ya armado (con su Mensajeria inyectada) desde main.py.
"""

from src.model.services.notificacion_service import NotificacionService
from src.view.consola_view import ConsolaView


class NotificacionController:
    def __init__(self, view: ConsolaView):
        self._view = view

    def enviar_notificacion(self, servicio: NotificacionService, mensaje: str) -> str:
        resultado = servicio.notificar(mensaje)
        self._view.mostrar_envio(resultado)
        return resultado

    def mostrar_titulo(self, titulo: str) -> None:
        self._view.mostrar_titulo(titulo)

    def mostrar_subtitulo(self, texto: str) -> None:
        self._view.mostrar_subtitulo(texto)
