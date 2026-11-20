# TP Patrones de Diseño – Singleton

Sistema de logs para una aplicación bancaria usando el patrón **Singleton**:
toda la aplicación usa una única instancia de `Logger` durante toda la
ejecución. Organizado con la misma arquitectura que los TPs anteriores:
Model – Vista – Controlador.

## Estructura del proyecto

```
TP-PatronesDiseñoSingleton/
├── src/
│   ├── main.py                          # Script de demo
│   ├── model/
│   │   ├── logger.py                    # Logger (Singleton)
│   │   └── services/
│   │       ├── login_service.py         # LoginService
│   │       ├── transfer_service.py      # TransferService
│   │       └── account_service.py       # AccountService
│   ├── view/
│   │   └── consola_view.py              # Toda la salida por consola
│   └── controller/
│       └── banco_controller.py          # Orquesta Model y Vista
└── tests/                                # Tests unitarios (unittest)
```

- `model/logger.py` tiene el `Logger`, que guarda los eventos de toda la
  aplicación.
- `model/services` tiene los tres servicios bancarios; cada uno obtiene el
  `Logger` haciendo `Logger()` y registra ahí sus eventos.
- **Vista** (`view/consola_view.py`) es la única capa que hace `print`: el
  `Logger` guarda los eventos y la vista los muestra.
- **Controlador** (`controller/banco_controller.py`) ejecuta las operaciones
  de los servicios y le pide a la vista que muestre los registros y la
  verificación de la instancia única.

## Requisitos

Python 3.10 o superior. No usa librerías externas.

## Cómo correr el script de demo

Desde `TP-PatronesDiseñoSingleton/`:

```bash
python -m src.main
```

Salida:

```
[INFO] Usuario fede inició sesión
[INFO] Transferencia realizada por $50000
[INFO] Consulta de saldo realizada
[INFO] Usuario fede cerró sesión
```

Después muestra el `id()` del logger que usa cada servicio. Es el mismo
número en todos los casos, lo que demuestra que hay un solo objeto `Logger`
(el número cambia en cada ejecución).

## Cómo correr los tests unitarios

```bash
python -m unittest discover -v tests
```

## Diagrama de clases

```mermaid
classDiagram
    namespace model {
        class Logger {
            <<Singleton>>
            -_instancia: Logger$
            -_registros: List~str~
            +__new__() Logger
            +log(mensaje: str)
            +registros() List~str~
            +limpiar()
        }
    }

    namespace services {
        class LoginService {
            -logger: Logger
            +iniciar_sesion(usuario)
            +cerrar_sesion(usuario)
        }
        class TransferService {
            -logger: Logger
            +transferir(monto)
        }
        class AccountService {
            -saldo: float
            -logger: Logger
            +consultar_saldo() float
        }
    }

    namespace view {
        class ConsolaView {
            +mostrar_registros(registros)
            +mostrar_instancias(instancias)
            +mostrar_verificacion(misma_instancia)
        }
    }

    namespace controller {
        class BancoController {
            +simular_sesion(usuario, monto)
            +mostrar_registros()
            +verificar_instancia_unica() bool
        }
    }

    Logger --> Logger : _instancia (única)
    LoginService --> Logger : usa
    TransferService --> Logger : usa
    AccountService --> Logger : usa
    BancoController --> LoginService
    BancoController --> TransferService
    BancoController --> AccountService
    BancoController --> ConsolaView : muestra resultados
```

`_instancia` está subrayado/marcado como estático (`$`) porque es un
atributo **de clase**: pertenece a la clase `Logger`, no a cada objeto, y
ahí se guarda la única instancia.

## Captura de la ejecución

![1795207174780](image/README/1795207174780.png)

## ¿Cómo se garantiza que haya un solo Logger?

En Python, al hacer `Logger()` primero se ejecuta `__new__` (que **crea**
el objeto) y después `__init__` (que lo **inicializa**). El `Logger`
sobrescribe `__new__`:

```python
def __new__(cls):
    if cls._instancia is None:
        cls._instancia = super().__new__(cls)
        cls._instancia._registros = []
    return cls._instancia
```

- La primera vez que alguien hace `Logger()`, `_instancia` está vacía:
  se crea el objeto y se guarda en la clase.
- Todas las veces siguientes se devuelve ese mismo objeto, sin crear otro.

La lista de registros se crea dentro de `__new__` y no en un `__init__`,
porque `__init__` se ejecuta en **cada** llamada a `Logger()`, aunque el
objeto ya exista: si la lista se creara ahí, cada servicio nuevo borraría
los eventos registrados por los anteriores.

La verificación de que todas las clases usan la misma instancia está en la
demo (mismo `id()` para todos) y en los tests (`assertIs`, que compara si
dos variables apuntan exactamente al mismo objeto).
