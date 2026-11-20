"""
Implementaciones concretas de Mensajeria: Email, WhatsApp y SMS.

Cada canal recibe su destinatario en el constructor porque el "a quién"
depende del canal (un mail, un número de teléfono...). De esta forma el
método enviar(mensaje) queda igual para todos, que es justamente lo que
permite intercambiarlos.

Ninguna de estas clases hace print: devuelven el texto del envío simulado
y la Vista es la única que lo muestra.
"""

from src.model.domain.mensajeria import Mensajeria


class EmailService(Mensajeria):
    def __init__(self, direccion: str):
        self.direccion = direccion

    def enviar(self, mensaje: str) -> str:
        return f"[Email] Enviando correo a {self.direccion}: {mensaje}"


class WhatsAppService(Mensajeria):
    def __init__(self, telefono: str):
        self.telefono = telefono

    def enviar(self, mensaje: str) -> str:
        return f"[WhatsApp] Enviando mensaje a {self.telefono}: {mensaje}"


class SMSService(Mensajeria):
    def __init__(self, telefono: str):
        self.telefono = telefono

    def enviar(self, mensaje: str) -> str:
        return f"[SMS] Enviando SMS a {self.telefono}: {mensaje}"
