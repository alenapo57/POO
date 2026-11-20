"""Tests unitarios para src.model.services.notificacion_service (DIP)."""

import unittest

from src.model.domain.mensajeria import Mensajeria
from src.model.services import notificacion_service
from src.model.services.canal_push import PushService
from src.model.services.canales import EmailService, SMSService, WhatsAppService
from src.model.services.notificacion_service import NotificacionService


class MensajeriaFalsa(Mensajeria):
    """Canal de prueba: guarda los mensajes que recibe en vez de "enviarlos".
    Que se pueda testear así es otra ventaja de depender de una abstracción."""

    def __init__(self):
        self.mensajes_recibidos = []

    def enviar(self, mensaje: str) -> str:
        self.mensajes_recibidos.append(mensaje)
        return f"[Falsa] {mensaje}"


class TestNotificacionService(unittest.TestCase):
    def test_delega_el_envio_en_la_mensajeria_inyectada(self):
        falsa = MensajeriaFalsa()
        servicio = NotificacionService(falsa)

        resultado = servicio.notificar("Hola")

        self.assertEqual(falsa.mensajes_recibidos, ["Hola"])
        self.assertEqual(resultado, "[Falsa] Hola")

    def test_se_pueden_intercambiar_los_canales_sin_cambiar_la_clase(self):
        canales = [
            EmailService("juan@mail.com"),
            WhatsAppService("+54 9 11 1234-5678"),
            SMSService("+54 9 11 1234-5678"),
            PushService("celular-juan"),
        ]
        for canal in canales:
            servicio = NotificacionService(canal)
            self.assertEqual(servicio.notificar("Hola"), canal.enviar("Hola"))

    def test_no_depende_de_ningun_canal_concreto(self):
        # El módulo de NotificacionService no importa ninguna clase concreta,
        # solo la abstracción Mensajeria.
        for nombre in ("EmailService", "WhatsAppService", "SMSService", "PushService"):
            self.assertFalse(hasattr(notificacion_service, nombre), nombre)
        self.assertTrue(hasattr(notificacion_service, "Mensajeria"))


if __name__ == "__main__":
    unittest.main()
