"""
Abstracción central del principio DIP: todo medio de comunicación por el
que se pueda mandar una notificación tiene que implementar esta interfaz.

Vive en `domain` porque es el CONTRATO que necesita la lógica de
notificaciones ("algo que sepa enviar un mensaje"), sin saber nada de
cómo se manda un email, un WhatsApp o un SMS. Esos detalles son
implementaciones concretas y por eso viven en `services`.

Así las dos partes dependen de la abstracción:
- NotificacionService (alto nivel) usa una Mensajeria.
- EmailService, WhatsAppService, SMSService (bajo nivel) la implementan.
"""

from abc import ABC, abstractmethod


class Mensajeria(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> str:
        """Simula el envío del mensaje y devuelve un texto que describe
        el envío realizado (la Vista es la que se encarga de mostrarlo)."""
