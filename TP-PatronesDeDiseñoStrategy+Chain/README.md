# TP Patrones de Diseño – Strategy + Chain of Responsibility

Tienda online que calcula el precio final de una compra (**Strategy**) y
luego valida el pedido resultante a través de una cadena de controles
(**Chain of Responsibility**), organizado con la arquitectura
Model (domain + services + dao) – Vista – Controlador.

## Estructura del proyecto

```
TP-PatronesDeDiseño/
├── src/
│   ├── main.py                              # Composition root / demo
│   ├── model/
│   │   ├── utils.py                         # formatear_precio (compartido)
│   │   ├── domain/                          # Entidades y contratos
│   │   │   ├── compra.py                    # Compra
│   │   │   ├── pedido.py                    # Pedido
│   │   │   ├── estrategia_descuento.py      # Interfaz Strategy
│   │   │   └── handler.py                   # Clase abstracta Chain of Responsibility
│   │   ├── services/                        # Reglas de negocio
│   │   │   ├── estrategias_precio.py        # ClienteVIP, EnvioExpress, DescuentoBlackFriday, ...
│   │   │   ├── calculo_precio_service.py    # Ejecuta el Strategy sobre una Compra
│   │   │   ├── validadores_pedido.py        # ValidarCliente, ValidarStock, ValidarPago, ValidarLimiteCompra
│   │   │   └── validacion_pedido_service.py # Arma y ejecuta la cadena
│   │   └── dao/
│   │       └── pedido_dao.py                # PedidoDAO (interfaz) + PedidoDAOMemoria
│   ├── view/
│   │   └── consola_view.py                  # Toda la salida por consola
│   └── controller/
│       └── tienda_controller.py             # Orquesta Model y Vista
└── tests/                                    # Tests unitarios (unittest)
```

**Model** = `domain` + `services` + `dao`:

- `domain` tiene las entidades (`Compra`, `Pedido`) y los **contratos** de
  los dos patrones (`EstrategiaDescuento`, `Handler`), sin ninguna regla de
  negocio concreta.
- `services` tiene el **comportamiento del sistema**: las implementaciones
  concretas de Strategy (reglas de descuento/recargo) y de Chain of
  Responsibility (validadores), más los dos servicios que las ejecutan.
- `dao` persiste los `Pedido` ya procesados.

**Vista** (`view/consola_view.py`) es la única capa que hace `print`.
**Controlador** (`controller/tienda_controller.py`) conecta Vista y Model,
sin reglas de negocio propias.

## Cómo correr el script de demo

Desde `TP-PatronesDeDiseño/`:

```bash
python -m src.main
```

## Cómo correr los tests unitarios

```bash
python -m unittest discover -v tests
```

## Diagrama de clases

```mermaid
classDiagram
    namespace domain {
        class Compra {
            -precio_inicial: float
            -cantidad_productos: int
            -estrategias: List~EstrategiaDescuento~
            +agregar_estrategia(e) Compra
        }
        class Pedido {
            +id_pedido: str
            +precio_final: float
            +aprobado: bool
            +pasos: List~tuple~
            +registrar_paso(handler, ok, motivo)
            +aprobar()
            +rechazar(handler, motivo)
        }
        class EstrategiaDescuento {
            <<interface>>
            +aplicar(compra, precio_actual) float
            +describir() str
        }
        class Handler {
            <<abstract>>
            -siguiente: Handler
            +set_siguiente(h) Handler
            +manejar(pedido) bool
            +validar(pedido)* tuple
            +nombre()* str
        }
    }

    namespace services {
        class ClienteComun
        class ClientePremium
        class ClienteVIP
        class DescuentoPorCantidad
        class EnvioRetiroSucursal
        class EnvioNormal
        class EnvioExpress
        class PromocionPorcentual
        class DescuentoBlackFriday
        class CalculoPrecioService {
            +calcular(compra) float
        }
        class ValidarCliente
        class ValidarStock
        class ValidarPago
        class ValidarLimiteCompra
        class ValidacionPedidoService {
            +procesar(pedido) bool
        }
    }

    namespace dao {
        class PedidoDAO {
            <<interface>>
            +guardar(pedido)
            +buscar_por_id(id) Pedido
            +listar() List~Pedido~
        }
        class PedidoDAOMemoria
    }

    namespace view {
        class ConsolaView {
            +mostrar_calculo_compra(compra)
            +mostrar_resultado_pedido(pedido)
        }
    }

    namespace controller {
        class TiendaController {
            +calcular_precio_compra(compra) float
            +procesar_pedido(pedido, service) bool
        }
    }

    EstrategiaDescuento <|.. ClienteComun
    EstrategiaDescuento <|.. ClientePremium
    EstrategiaDescuento <|.. ClienteVIP
    EstrategiaDescuento <|.. DescuentoPorCantidad
    EstrategiaDescuento <|.. EnvioRetiroSucursal
    EstrategiaDescuento <|.. EnvioNormal
    EstrategiaDescuento <|.. EnvioExpress
    EstrategiaDescuento <|.. PromocionPorcentual
    EstrategiaDescuento <|.. DescuentoBlackFriday
    Compra o-- "0..*" EstrategiaDescuento : usa
    CalculoPrecioService ..> Compra : calcula precio_final

    Handler <|-- ValidarCliente
    Handler <|-- ValidarStock
    Handler <|-- ValidarPago
    Handler <|-- ValidarLimiteCompra
    Handler --> Handler : siguiente
    ValidacionPedidoService o-- Handler : arma cadena
    ValidacionPedidoService ..> Pedido : valida

    PedidoDAO <|.. PedidoDAOMemoria

    TiendaController --> CalculoPrecioService
    TiendaController --> ValidacionPedidoService
    TiendaController --> PedidoDAO
    TiendaController --> ConsolaView : muestra resultados
```

`Compra` acumula un `precio_final` combinando las `EstrategiaDescuento`
que se le agregaron (Strategy), a través de `CalculoPrecioService`. Ese
`precio_final` pasa a formar parte de un `Pedido`, que `ValidacionPedidoService`
hace recorrer la cadena de `Handler` (Chain of Responsibility) para ser
aprobado o rechazado. Los dos patrones son independientes entre sí; se
comunican únicamente a través del dato `precio_final`, y `TiendaController`
es el único que conoce a ambos servicios.

## Preguntas

**¿Qué problema resuelve Strategy?**
Evita tener un único método gigante con `if/elif` para cada combinación
posible de cliente, cantidad, envío y promoción. Cada regla de precio
queda encapsulada en su propia clase de `services`, intercambiable en
tiempo de ejecución, y se pueden agregar reglas nuevas (por ejemplo
`DescuentoBlackFriday`) sin tocar el código que ya funciona (principio
abierto/cerrado).

**¿Por qué una compra puede necesitar varias estrategias?**
Porque las reglas del negocio no son excluyentes: el mismo pedido puede
tener a la vez un tipo de cliente, un descuento por cantidad, una
promoción especial y un costo de envío. `Compra` no aplica "una"
estrategia sino una lista de estrategias, que `CalculoPrecioService`
aplica en secuencia sobre el precio acumulado; por eso el orden de
agregado importa (los descuentos porcentuales se calculan siempre sobre
el precio ya afectado por las reglas anteriores).

**¿Qué problema resuelve Chain of Responsibility?**
Evita que un único método/objeto conozca y ejecute todas las
validaciones del pedido (cliente, stock, pago, límite de compra, etc.).
Cada control es un `Handler` de `services` que sólo sabe validar una
cosa y pasar el pedido al siguiente. Se pueden agregar, quitar o
reordenar controles (como `ValidarLimiteCompra`) sin modificar los
demás.

**¿Qué sucede cuando un elemento de la cadena rechaza el pedido?**
El `Handler` que detecta el problema llama a `pedido.rechazar(...)`,
guarda el motivo y devuelve `False` sin invocar al siguiente elemento de
la cadena: el procesamiento se detiene ahí mismo y ninguna validación
posterior se ejecuta (ver `PED-002`, que falla en `ValidarStock` y nunca
llega a `ValidarPago`).

## Decisiones de arquitectura (Model / Vista / Controlador)

**¿Por qué los contratos (`EstrategiaDescuento`, `Handler`) están en
`domain` y las implementaciones concretas en `services`?**
Sí, porque `domain` modela los conceptos del problema (qué es una
`Compra`, qué es un `Pedido`, que una compra "puede tener reglas de
precio") sin conocer ningún número de negocio. Los porcentajes, montos y
condiciones concretas (15% VIP, +$10.000 de envío Express, el límite de
$500.000) son el comportamiento del sistema, que es la responsabilidad
que le corresponde a `services`. Separarlos así permite cambiar una
regla de negocio sin tocar la estructura del modelo, y viceversa.

**¿Por qué se agregó una capa DAO si el TP no pide persistencia?**
Sí, porque contemplar todos los aspectos del proyecto (diseño,
arquitectura, implementación, pruebas, mantenimiento) implica dejar el
"enchufe" de persistencia listo desde el diseño. Se definió como una
interfaz (`PedidoDAO`) con una implementación en memoria
(`PedidoDAOMemoria`): el día que el sistema necesite guardar los
pedidos en una base de datos real, alcanza con escribir una nueva clase
que implemente `PedidoDAO`, sin tocar `services`, `controller` ni
`view`.

**¿Por qué `Compra` no tiene su propio DAO?**
No, porque `Compra` es un objeto de cálculo transitorio: existe sólo
para reunir los datos que necesita `CalculoPrecioService` y producir un
`precio_final`, que es lo que efectivamente viaja hacia el `Pedido` y se
persiste. No hay ningún caso de uso que necesite volver a consultar una
`Compra` más adelante, así que agregarle un DAO propio sería
persistencia sin justificación.

**¿Por qué toda la impresión por consola vive en `ConsolaView` y no en
los `services` o en `Handler`?**
Sí, porque así el Controlador y los Services no dependen de "cómo" se le
muestra algo al usuario: sólo calculan datos y los dejan disponibles
(`compra.historial`, `pedido.pasos`). Si mañana este sistema necesitara
una interfaz web en lugar de la consola, alcanza con escribir otra vista
que consuma los mismos `services` sin modificarlos.

## Desafío (Open/Closed)

- `DescuentoBlackFriday` se agregó como una clase nueva en
  `services/estrategias_precio.py` que hereda de `EstrategiaDescuento`;
  ninguna estrategia existente se modificó.
- `ValidarLimiteCompra` se agregó como una clase nueva en
  `services/validadores_pedido.py` que hereda de `Handler`;
  `ValidarCliente`, `ValidarStock` y `ValidarPago` quedaron intactos.
  `ValidacionPedidoService(incluir_limite_compra=True)` simplemente la
  enchufa al final de la cadena existente.
