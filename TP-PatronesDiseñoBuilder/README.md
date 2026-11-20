# TP Patrones de Diseño – Builder

Sistema para generar cuentas bancarias usando el patrón **Builder**, para
evitar un constructor con demasiados parámetros. Organizado con la misma
arquitectura que los TPs anteriores: Model (domain + services) – Vista –
Controlador.

## Estructura del proyecto

```
TP-PatronesDiseñoBuilder/
├── src/
│   ├── main.py                              # Script de demo
│   ├── model/
│   │   ├── utils.py                         # formatear_monto ($ / US$)
│   │   ├── domain/
│   │   │   ├── tipos.py                     # Enums TipoCuenta y Moneda
│   │   │   ├── cuenta_bancaria.py           # CuentaBancaria (el producto)
│   │   │   └── cuenta_bancaria_builder.py   # CuentaBancariaBuilder
│   │   └── services/
│   │       └── cuenta_director.py           # CuentaDirector (cliente básico / premium)
│   ├── view/
│   │   └── consola_view.py                  # Toda la salida por consola
│   └── controller/
│       └── cuenta_controller.py             # Orquesta Model y Vista
└── tests/                                    # Tests unitarios (unittest)
```

- `domain` tiene la entidad `CuentaBancaria`, los tipos posibles y el
  `CuentaBancariaBuilder` que sabe armarla paso a paso.
- `services` tiene el `CuentaDirector`, con las configuraciones de cuenta
  que el banco ofrece habitualmente (los ejemplos de la consigna).
- **Vista** (`view/consola_view.py`) es la única capa que hace `print`.
- **Controlador** (`controller/cuenta_controller.py`) le pide al builder que
  construya la cuenta y a la vista que la muestre (o que muestre el error).

## Requisitos

Python 3.10 o superior. No usa librerías externas.

## Cómo correr el script de demo

Desde `TP-PatronesDiseñoBuilder/`:

```bash
python -m src.main
```

Muestra:

1. Los dos ejemplos de la consigna (cliente básico y premium), armados con el Director.
2. Otras configuraciones armadas directamente con el Builder.
3. Configuraciones inválidas que `build()` rechaza.

## Cómo correr los tests unitarios

```bash
python -m unittest discover -v tests
```

## Diagrama de clases

```mermaid
classDiagram
    namespace domain {
        class TipoCuenta {
            <<enumeration>>
            CAJA_DE_AHORRO
            CUENTA_CORRIENTE
        }
        class Moneda {
            <<enumeration>>
            ARS
            USD
        }
        class CuentaBancaria {
            -titular: str
            -dni: str
            -tipo: TipoCuenta
            -moneda: Moneda
            -tarjeta_debito: bool
            -chequera: bool
            -home_banking: bool
            -limite_extraccion: float
            +CuentaBancaria(builder: CuentaBancariaBuilder)
        }
        class CuentaBancariaBuilder {
            +titular: str
            +dni: str
            +tipo: TipoCuenta
            +moneda: Moneda
            +tarjeta_debito: bool
            +chequera: bool
            +home_banking: bool
            +limite_extraccion: float
            +CuentaBancariaBuilder(titular, dni)
            +caja_de_ahorro() CuentaBancariaBuilder
            +cuenta_corriente() CuentaBancariaBuilder
            +en_pesos() CuentaBancariaBuilder
            +en_dolares() CuentaBancariaBuilder
            +con_tarjeta_debito() CuentaBancariaBuilder
            +con_chequera() CuentaBancariaBuilder
            +con_home_banking() CuentaBancariaBuilder
            +con_limite_extraccion(monto) CuentaBancariaBuilder
            +build() CuentaBancaria
            -validar()
        }
    }

    namespace services {
        class CuentaDirector {
            +construir_cliente_basico(builder) CuentaBancariaBuilder
            +construir_cliente_premium(builder) CuentaBancariaBuilder
        }
    }

    namespace view {
        class ConsolaView {
            +mostrar_cuenta(cuenta)
            +mostrar_error(mensaje)
        }
    }

    namespace controller {
        class CuentaController {
            +crear_cuenta(builder) CuentaBancaria
        }
    }

    CuentaBancariaBuilder ..> CuentaBancaria : build() crea
    CuentaBancaria --> TipoCuenta
    CuentaBancaria --> Moneda
    CuentaDirector ..> CuentaBancariaBuilder : configura
    CuentaController ..> CuentaBancariaBuilder : usa
    CuentaController --> ConsolaView : muestra resultados
```

## Captura de la ejecución

![1795206988806](image/README/1795206988806.png)

![1795207027029](image/README/1795207027029.png)

## ¿Por qué usar Builder en este caso?

Sin el patrón, crear una cuenta premium sería algo así:

```python
CuentaBancaria("Laura Fernández", "28987654", "Cuenta Corriente", "USD", True, True, True, 2000000)
```

Con 8 parámetros, varios de ellos `True`/`False` seguidos, es muy fácil
equivocarse de orden sin que el programa avise. Además, para una cuenta
básica habría que pasar igual todos los valores, aunque no se usen.

Con el Builder la misma cuenta se lee sola:

```python
(CuentaBancariaBuilder("Laura Fernández", "28987654")
    .cuenta_corriente()
    .en_dolares()
    .con_home_banking()
    .con_tarjeta_debito()
    .con_chequera()
    .con_limite_extraccion(2_000_000)
    .build())
```

- Solo se indica lo que cambia respecto de los valores por defecto.
- `build()` valida la configuración completa antes de crear la cuenta (por
  ejemplo, que no haya chequera en una Caja de Ahorro), así que nunca
  existe una cuenta inválida o a medio armar.
- La `CuentaBancaria` creada no se puede modificar: sus atributos son
  privados y solo tienen getters.
- El `CuentaDirector` guarda las configuraciones que se repiten (cliente
  básico, cliente premium) en un solo lugar.
