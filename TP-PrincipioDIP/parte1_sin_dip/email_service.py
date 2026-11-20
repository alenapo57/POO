"""Servicio concreto que simula el envío de un correo electrónico."""


class EmailService:
    def enviar_email(self, destinatario: str, mensaje: str) -> str:
        return f"[Email] Enviando correo a {destinatario}: {mensaje}"
