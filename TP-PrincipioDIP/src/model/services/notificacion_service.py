"""
NotificacionService aplicando DIP.

Comparado con la Parte 1:
- Ya NO crea su dependencia: la recibe por constructor (inyección de
  dependencias). Quien arma el objeto decide qué canal usar.
- Ya NO conoce ninguna clase concreta: solo sabe que tiene "una Mensajeria"
  y que le puede pedir enviar(mensaje).

Por eso no hay ningún if/switch para elegir el canal, ni ningún
EmailService() / WhatsAppService() adentro de esta clase. Para agregar un
canal nuevo no hace falta tocar este archivo.
"""

from src.model.domain.mensajeria import Mensajeria


class NotificacionService:
    def __init__(self, mensajeria: Mensajeria):
        self._mensajeria = mensajeria

    def notificar(self, mensaje: str) -> str:
        return self._mensajeria.enviar(mensaje)
