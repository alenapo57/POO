"""
DESAFÍO OPCIONAL - Enviar una misma notificación por varios canales a la vez.

MensajeriaMultiple ES una Mensajeria (implementa la misma interfaz) que
por dentro TIENE una lista de otras Mensajeria. Cuando le piden enviar,
se lo pasa a cada una de ellas. (Es la idea del patrón Composite.)

Como para afuera se ve igual que cualquier otro canal, NotificacionService
la recibe por constructor sin enterarse de que en realidad son varios.
No hizo falta modificar NotificacionService ni ninguno de los canales
existentes: es una clase nueva que se apoya en la misma abstracción.
"""

from src.model.domain.mensajeria import Mensajeria


class MensajeriaMultiple(Mensajeria):
    def __init__(self, canales: list[Mensajeria]):
        self._canales = list(canales)

    def enviar(self, mensaje: str) -> str:
        resultados = [canal.enviar(mensaje) for canal in self._canales]
        return "\n".join(resultados)
