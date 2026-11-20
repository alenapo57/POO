"""
Extensión del sistema: nuevo canal de notificaciones push.

Se agrega en un archivo NUEVO, como una implementación más de Mensajeria.
Para incorporarlo no hizo falta modificar NotificacionService, ni
Mensajeria, ni los canales que ya existían (Email, WhatsApp, SMS): el
sistema se extiende agregando código, no cambiando el que ya funciona.
"""

from src.model.domain.mensajeria import Mensajeria


class PushService(Mensajeria):
    def __init__(self, dispositivo: str):
        self.dispositivo = dispositivo

    def enviar(self, mensaje: str) -> str:
        return f"[Push] Enviando notificación push al dispositivo {self.dispositivo}: {mensaje}"
