"""
Script de demostración del TP Principio DIP, organizado siguiendo la
arquitectura Model (domain + services) - Vista - Controlador.

main.py es el "composition root": el ÚNICO lugar del programa donde se
crean las clases concretas (EmailService, WhatsAppService, ...) y se
inyectan en NotificacionService. Así ninguna otra clase tiene que
conocerlas.

Se corre desde TP-PrincipioDIP/ con:
    python -m src.main
"""

from src.controller.notificacion_controller import NotificacionController
from src.model.services.canal_push import PushService
from src.model.services.canales import EmailService, SMSService, WhatsAppService
from src.model.services.mensajeria_multiple import MensajeriaMultiple
from src.model.services.notificacion_service import NotificacionService
from src.view.consola_view import ConsolaView

MENSAJE = "Tu pedido #1024 fue despachado y llega mañana."


def demo_intercambio_de_canales(controller: NotificacionController) -> None:
    controller.mostrar_titulo("PARTE 2 - DIP: mismo NotificacionService, distintos canales")

    # La misma clase NotificacionService sirve para cualquier canal: lo
    # único que cambia es la Mensajeria que se le pasa por constructor.
    canales = [
        ("Email", EmailService("juan.perez@mail.com")),
        ("WhatsApp", WhatsAppService("+54 9 11 4567-8910")),
        ("SMS", SMSService("+54 9 11 4567-8910")),
    ]
    for nombre, canal in canales:
        controller.mostrar_subtitulo(f"NotificacionService con {nombre}:")
        controller.enviar_notificacion(NotificacionService(canal), MENSAJE)


def demo_nuevo_canal_push(controller: NotificacionController) -> None:
    controller.mostrar_titulo("PARTE 3 - Nuevo canal Push, sin modificar NotificacionService")

    controller.mostrar_subtitulo("NotificacionService con Push:")
    servicio_push = NotificacionService(PushService("celular-juan-perez"))
    controller.enviar_notificacion(servicio_push, MENSAJE)


def demo_desafio_multiples_canales(controller: NotificacionController) -> None:
    controller.mostrar_titulo("DESAFÍO - Misma notificación por varios canales a la vez")

    controller.mostrar_subtitulo("NotificacionService con MensajeriaMultiple (4 canales):")
    todos_los_canales = MensajeriaMultiple([
        EmailService("juan.perez@mail.com"),
        WhatsAppService("+54 9 11 4567-8910"),
        SMSService("+54 9 11 4567-8910"),
        PushService("celular-juan-perez"),
    ])
    controller.enviar_notificacion(NotificacionService(todos_los_canales), MENSAJE)

    controller.mostrar_subtitulo("NotificacionService con MensajeriaMultiple (solo SMS + Push):")
    urgente = MensajeriaMultiple([
        SMSService("+54 9 11 4567-8910"),
        PushService("celular-juan-perez"),
    ])
    controller.enviar_notificacion(NotificacionService(urgente), "URGENTE: no pudimos procesar tu pago.")


def main() -> None:
    controller = NotificacionController(view=ConsolaView())

    demo_intercambio_de_canales(controller)
    demo_nuevo_canal_push(controller)
    demo_desafio_multiples_canales(controller)


if __name__ == "__main__":
    main()
