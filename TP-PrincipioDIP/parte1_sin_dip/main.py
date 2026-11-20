"""
Script de la PARTE 1: ejecuta la versión acoplada y muestra una
notificación en consola.

Se corre desde TP-PrincipioDIP/ con:
    python -m parte1_sin_dip.main
"""

from parte1_sin_dip.notificacion_service import NotificacionService


def main() -> None:
    print("=" * 65)
    print("PARTE 1 - Implementación inicial (sin DIP)")
    print("=" * 65)

    servicio = NotificacionService()
    print(servicio.notificar("juan.perez@mail.com", "Tu pedido fue despachado."))

    # Si quisiéramos mandar este mismo mensaje por WhatsApp no hay forma de
    # hacerlo sin entrar a modificar NotificacionService.


if __name__ == "__main__":
    main()
