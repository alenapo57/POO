"""Tests unitarios para la abstracción Mensajeria y sus canales concretos."""

import unittest

from src.model.domain.mensajeria import Mensajeria
from src.model.services.canal_push import PushService
from src.model.services.canales import EmailService, SMSService, WhatsAppService


class TestMensajeria(unittest.TestCase):
    def test_no_se_puede_instanciar_la_abstraccion(self):
        with self.assertRaises(TypeError):
            Mensajeria()

    def test_un_canal_sin_enviar_no_se_puede_instanciar(self):
        class CanalIncompleto(Mensajeria):
            pass

        with self.assertRaises(TypeError):
            CanalIncompleto()


class TestCanales(unittest.TestCase):
    def test_todos_los_canales_son_mensajeria(self):
        canales = [
            EmailService("juan@mail.com"),
            WhatsAppService("+54 9 11 1234-5678"),
            SMSService("+54 9 11 1234-5678"),
            PushService("celular-juan"),
        ]
        for canal in canales:
            self.assertIsInstance(canal, Mensajeria)

    def test_email_envia_al_correo_indicado(self):
        resultado = EmailService("juan@mail.com").enviar("Hola")
        self.assertEqual(resultado, "[Email] Enviando correo a juan@mail.com: Hola")

    def test_whatsapp_envia_al_telefono_indicado(self):
        resultado = WhatsAppService("+54 9 11 1234-5678").enviar("Hola")
        self.assertEqual(resultado, "[WhatsApp] Enviando mensaje a +54 9 11 1234-5678: Hola")

    def test_sms_envia_al_telefono_indicado(self):
        resultado = SMSService("+54 9 11 1234-5678").enviar("Hola")
        self.assertEqual(resultado, "[SMS] Enviando SMS a +54 9 11 1234-5678: Hola")

    def test_push_envia_al_dispositivo_indicado(self):
        resultado = PushService("celular-juan").enviar("Hola")
        self.assertEqual(resultado, "[Push] Enviando notificación push al dispositivo celular-juan: Hola")


if __name__ == "__main__":
    unittest.main()
