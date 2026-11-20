"""
NotificacionService de la PARTE 1: depende DIRECTAMENTE de EmailService.

Este es el diseño que el TP pide criticar:
- crea el EmailService adentro del constructor (no se lo pueden pasar de afuera),
- llama a un método propio de EmailService (`enviar_email`),
así que la clase de alto nivel (la lógica de notificaciones) queda atada a
un detalle de bajo nivel (cómo se manda un email).
"""

from parte1_sin_dip.email_service import EmailService


class NotificacionService:
    def __init__(self):
        self._email_service = EmailService()

    def notificar(self, destinatario: str, mensaje: str) -> str:
        return self._email_service.enviar_email(destinatario, mensaje)
