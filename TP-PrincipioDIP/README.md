# TP Principio DIP – SOLID

Sistema de notificaciones que aplica el **Principio de Inversión de
Dependencias (DIP)** y la **inyección de dependencias por constructor**,
para poder agregar nuevos medios de comunicación (Email, WhatsApp, SMS,
Push...) sin modificar la lógica principal de notificaciones.

El proyecto sigue la misma arquitectura que los TPs anteriores:
Model (domain + services) – Vista – Controlador.

## Estructura del proyecto

```
TP-PrincipioDIP/
├── parte1_sin_dip/                    # PARTE 1: versión inicial acoplada (sin DIP)
│   ├── email_service.py               # EmailService
│   ├── notificacion_service.py        # Crea EmailService adentro -> el problema
│   └── main.py
├── src/                               # PARTES 2 y 3 + desafío (con DIP)
│   ├── main.py                        # Composition root / demo
│   ├── model/
│   │   ├── domain/
│   │   │   └── mensajeria.py          # Mensajeria (clase abstracta)
│   │   └── services/
│   │       ├── canales.py             # EmailService, WhatsAppService, SMSService
│   │       ├── notificacion_service.py # Recibe una Mensajeria por constructor
│   │       ├── canal_push.py          # PushService (Parte 3)
│   │       └── mensajeria_multiple.py # MensajeriaMultiple (desafío opcional)
│   ├── view/
│   │   └── consola_view.py            # Toda la salida por consola
│   └── controller/
│       └── notificacion_controller.py # Conecta Model y Vista
└── tests/                             # Tests unitarios (unittest)
```

**Model** = `domain` + `services`:

- `domain` tiene el **contrato** `Mensajeria`: "algo que sabe enviar un
  mensaje", sin saber cómo.
- `services` tiene las implementaciones concretas de cada canal y el
  `NotificacionService`, que solo conoce la abstracción.

**Vista** (`view/consola_view.py`) es la única capa que hace `print`: los
canales devuelven el texto del envío simulado y la vista lo muestra.
**Controlador** (`controller/notificacion_controller.py`) recibe un
`NotificacionService` ya armado, lo ejecuta y le pasa el resultado a la vista.

`src/main.py` es el único lugar donde se crean los canales concretos y se
inyectan en `NotificacionService`.

No hay capa DAO porque el TP no pide guardar las notificaciones.

## Requisitos

Python 3.10 o superior. No usa librerías externas.

## Cómo ejecutar el proyecto

Todos los comandos se corren desde la carpeta `TP-PrincipioDIP/`.

**Parte 1 (versión sin DIP):**

```bash
python -m parte1_sin_dip.main
```

**Partes 2, 3 y desafío (versión con DIP):**

```bash
python -m src.main
```

Muestra los 4 canales (Email, WhatsApp, SMS y Push) usando siempre la misma
clase `NotificacionService`, y después el envío por varios canales a la vez.

## Cómo correr los tests unitarios

```bash
python -m unittest discover -v tests
```

## Diagrama de clases (solución final)

```mermaid
classDiagram
    namespace domain {
        class Mensajeria {
            <<abstract>>
            +enviar(mensaje: str)* str
        }
    }

    namespace services {
        class EmailService {
            +direccion: str
            +enviar(mensaje: str) str
        }
        class WhatsAppService {
            +telefono: str
            +enviar(mensaje: str) str
        }
        class SMSService {
            +telefono: str
            +enviar(mensaje: str) str
        }
        class PushService {
            +dispositivo: str
            +enviar(mensaje: str) str
        }
        class MensajeriaMultiple {
            -canales: List~Mensajeria~
            +enviar(mensaje: str) str
        }
        class NotificacionService {
            -mensajeria: Mensajeria
            +NotificacionService(mensajeria: Mensajeria)
            +notificar(mensaje: str) str
        }
    }

    namespace view {
        class ConsolaView {
            +mostrar_titulo(titulo)
            +mostrar_subtitulo(texto)
            +mostrar_envio(resultado)
        }
    }

    namespace controller {
        class NotificacionController {
            +enviar_notificacion(servicio, mensaje) str
        }
    }

    Mensajeria <|-- EmailService
    Mensajeria <|-- WhatsAppService
    Mensajeria <|-- SMSService
    Mensajeria <|-- PushService
    Mensajeria <|-- MensajeriaMultiple
    MensajeriaMultiple o-- "0..*" Mensajeria : canales
    NotificacionService --> Mensajeria : depende de la abstracción

    NotificacionController ..> NotificacionService : usa
    NotificacionController --> ConsolaView : muestra resultados
```

La flecha importante es `NotificacionService --> Mensajeria`:
`NotificacionService` no tiene ninguna flecha hacia `EmailService`,
`WhatsAppService`, etc. Tanto la clase de alto nivel (`NotificacionService`)
como las de bajo nivel (los canales) apuntan a la abstracción `Mensajeria`.
Esa es la "inversión" de la dependencia: en la Parte 1 la flecha iba
directo de `NotificacionService` a `EmailService`.

Diagrama de la Parte 1, para comparar:

```mermaid
classDiagram
    class NotificacionService {
        -email_service: EmailService
        +notificar(destinatario, mensaje) str
    }
    class EmailService {
        +enviar_email(destinatario, mensaje) str
    }
    NotificacionService --> EmailService : crea y usa directamente
```

## Capturas de la ejecución

Parte 1:

![1795205734681](image/README/1795205734681.png)

Parte 2 y 3 + opcional:

![1795205793028](image/README/1795205793028.png)

## Preguntas – Parte 1

**¿Qué sucede si queremos enviar mensajes por WhatsApp?**
No se puede sin tocar el código existente. `NotificacionService` crea un
`EmailService` dentro de su constructor y llama a `enviar_email`, que es un
método propio de esa clase. No hay forma de pasarle otro medio de
comunicación desde afuera.

**¿Qué clase deberíamos modificar?**
`NotificacionService`, que es justamente la clase con la lógica principal.
Habría que agregarle un `WhatsAppService` y, para elegir entre los dos, algún
`if` según el tipo de mensaje. Lo mismo pasaría cada vez que se agregue un
canal nuevo (SMS, push...).

**¿Qué problema presenta este diseño?**
Alto acoplamiento: la clase de alto nivel (la lógica de notificaciones)
depende directamente de una clase de bajo nivel (cómo se manda un email).
Cada canal nuevo obliga a modificar una clase que ya funcionaba, y la clase
se va llenando de condicionales, con el riesgo de romper lo que ya andaba.
Además es difícil de testear, porque no se puede reemplazar el
`EmailService` por uno de prueba.

## Preguntas – Parte 4 (análisis conceptual)

**¿Qué establece el principio DIP de SOLID?**
Que los módulos de alto nivel no tienen que depender de los de bajo nivel:
los dos tienen que depender de abstracciones. Y que las abstracciones no
dependen de los detalles, sino al revés. En este TP, `NotificacionService`
(alto nivel) y los canales (bajo nivel) dependen los dos de `Mensajeria`.

**¿Qué diferencia existe entre depender de una clase concreta y depender de una interfaz?**
Si dependo de una clase concreta, quedo atado a esa implementación: si
quiero usar otra, tengo que cambiar mi código. Si dependo de una interfaz,
solo dependo de "qué se puede hacer" (`enviar(mensaje)`) y no de "cómo se
hace", así que me sirve cualquier clase que la implemente, incluso las que
todavía no existen.

**¿Qué es la inyección de dependencias?**
Es que un objeto no cree él mismo las cosas que necesita, sino que se las
pasen desde afuera. `NotificacionService` no hace `EmailService()`: recibe
una `Mensajeria` ya creada, y quien lo arma (en este caso `main.py`) decide
cuál le pasa.

**¿Qué ventajas tiene utilizar inyección por constructor?**

- La dependencia es obligatoria: no se puede crear un `NotificacionService`
  sin una mensajería, así que nunca queda "a medio armar".
- Queda a la vista qué necesita la clase con solo mirar el constructor.
- Es fácil de testear: en los tests se le pasa una `MensajeriaFalsa` que
  guarda los mensajes en vez de enviarlos.
- Se puede cambiar el canal sin tocar la clase, solo cambiando lo que se le
  pasa al crearla.

**¿Por qué el diseño desarrollado facilita agregar nuevas funcionalidades?**
Porque para agregar un canal alcanza con crear una clase nueva que herede de
`Mensajeria` e implemente `enviar`. Así se agregó `PushService` en la Parte 3
y `MensajeriaMultiple` en el desafío, sin cambiar ni una línea de
`NotificacionService` ni de los canales que ya existían.

**¿Qué relación existe entre DIP y el principio Open/Closed (OCP)?**
OCP dice que las clases tienen que estar abiertas a extensión y cerradas a
modificación. DIP es lo que lo hace posible en este caso: como
`NotificacionService` depende de la abstracción y no de los canales, el
sistema se puede extender con canales nuevos (abierto) sin modificar
`NotificacionService` (cerrado). Sin DIP, como en la Parte 1, cada canal
nuevo obligaba a modificar la clase.

## Desafío opcional

`MensajeriaMultiple` es una `Mensajeria` que por dentro tiene una lista de
otras `Mensajeria`; cuando le piden enviar, se lo pide a cada una. Como para
afuera es una mensajería más, se inyecta en `NotificacionService` igual que
cualquier canal y la notificación sale por todos a la vez. Es la idea del
patrón Composite, y no hizo falta modificar ninguna clase existente.
