"""Tests unitarios para src.model.services.mensajeria_multiple (desafío opcional)."""

import unittest

from src.model.domain.mensajeria import Mensajeria
from src.model.services.canal_push import PushService
from src.model.services.canales import EmailService, SMSService
from src.model.services.mensajeria_multiple import MensajeriaMultiple
from src.model.services.notificacion_service import NotificacionService


class TestMensajeriaMultiple(unittest.TestCase):
    def test_es_una_mensajeria(self):
        self.assertIsInstance(MensajeriaMultiple([]), Mensajeria)

    def test_envia_por_todos_los_canales_en_orden(self):
        multiple = MensajeriaMultiple([
            EmailService("juan@mail.com"),
            SMSService("+54 9 11 1234-5678"),
            PushService("celular-juan"),
        ])

        lineas = multiple.enviar("Hola").splitlines()

        self.assertEqual(len(lineas), 3)
        self.assertTrue(lineas[0].startswith("[Email]"))
        self.assertTrue(lineas[1].startswith("[SMS]"))
        self.assertTrue(lineas[2].startswith("[Push]"))

    def test_sin_canales_no_envia_nada(self):
        self.assertEqual(MensajeriaMultiple([]).enviar("Hola"), "")

    def test_se_inyecta_en_notificacion_service_como_cualquier_canal(self):
        multiple = MensajeriaMultiple([EmailService("juan@mail.com"), PushService("celular-juan")])
        resultado = NotificacionService(multiple).notificar("Hola")
        self.assertEqual(len(resultado.splitlines()), 2)

    def test_puede_contener_otra_mensajeria_multiple(self):
        urgente = MensajeriaMultiple([SMSService("+54 9 11 1234-5678"), PushService("celular-juan")])
        todos = MensajeriaMultiple([EmailService("juan@mail.com"), urgente])
        self.assertEqual(len(todos.enviar("Hola").splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
