"""
Patrón Singleton: Logger es el registrador de eventos de toda la aplicación
y tiene que existir UNA SOLA instancia durante toda la ejecución.

Cómo se logra en Python:
- `__new__` es el método que realmente crea el objeto (se ejecuta antes que
  `__init__`). Acá se sobrescribe para que la primera vez cree la instancia
  y la guarde en el atributo de clase `_instancia`; las veces siguientes
  devuelve esa misma instancia en lugar de crear una nueva.
- La lista de registros se inicializa dentro de `__new__` (y no en un
  `__init__`), porque `__init__` se ejecutaría en cada llamada a Logger()
  y borraría los registros anteriores.

Así, cualquier clase que haga Logger() -- LoginService, TransferService,
AccountService -- recibe exactamente el mismo objeto y todos los eventos
quedan en un único registro.
"""

from __future__ import annotations


class Logger:
    _instancia: Logger | None = None

    def __new__(cls) -> Logger:
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia._registros = []
        return cls._instancia

    def log(self, mensaje: str) -> None:
        self._registros.append(f"[INFO] {mensaje}")

    @property
    def registros(self) -> list[str]:
        # Se devuelve una copia para que nadie pueda modificar el registro
        # desde afuera sin pasar por log().
        return list(self._registros)

    def limpiar(self) -> None:
        self._registros.clear()
