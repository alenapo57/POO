# TP Patrones de Diseño – Builder + Singleton

## Consigna (resumen)
**Builder:** CuentaBancaria (titular, DNI, tipo CA/CC, moneda ARS/USD, tarjeta débito, chequera, home banking,
límite de extracción) + CuentaBancariaBuilder. Distintas configuraciones; mostrar los datos. Ejemplos: cliente
básico (CA, ARS, HB, débito) y premium (CC, USD, HB, débito, chequera, límite $2.000.000).
Entregables: UML, código, captura.

**Singleton:** Logger único para app bancaria, método log(mensaje). LoginService, TransferService, AccountService
lo usan; verificar misma instancia. Salida esperada:
[INFO] Usuario fede inició sesión / [INFO] Transferencia realizada por $50000 /
[INFO] Consulta de saldo realizada / [INFO] Usuario fede cerró sesión

## Decisiones (propuestas, esperando OK)
- Dos carpetas: `TP-PatronesDiseñoBuilder/` (ya existe, vacía) y `TP-PatronesDiseñoSingleton/` (nueva).
- Python + unittest + MVC como TP Strategy/DIP.
- Builder: titular y DNI obligatorios en el constructor del builder; resto con métodos encadenables; build() valida.
  Enums TipoCuenta y Moneda. Director con recetas cliente_basico / cliente_premium.
- Singleton: Logger con __new__ y atributo de clase; guarda registros en memoria y la Vista los muestra
  (regla: solo la Vista hace print). Los services obtienen el Logger con Logger() (no se inyecta).

## Plan
1. Builder: domain (enums, CuentaBancaria, CuentaBancariaBuilder), services (director), view, controller, main.
2. Builder: tests + README (UML, captura vacía).
3. Singleton: model/logger.py, services (Login/Transfer/Account), view, controller, main.
4. Singleton: tests + README.
5. Verificación final.

## Progreso
- [x] Análisis
- [x] Plan aprobado (dos carpetas, regla chequera solo CC incluida)
- [x] Paso 1: Builder código. CuentaBancaria(builder) con properties de solo lectura; Director recibe y devuelve el builder
  (GoF); utils.formatear_monto con "$" / "US$"; límite None = "Sin límite configurado". `python -m src.main` OK, sin prints fuera de view.
- [x] Paso 3: Singleton código. Logger con __new__ (registros se inicializan en __new__, no __init__), log() guarda
  "[INFO] ...", registros devuelve copia, limpiar() para tests. Services obtienen Logger() en su __init__ y lo exponen
  con property `logger`. BancoController recibe los services; verificar_instancia_unica muestra id(). Salida = esperada.
- [x] Paso 5: verificación final OK. Builder: demo + 14 tests; Singleton: demo + 9 tests, salida idéntica (diff) a la esperada.
  Sin prints fuera de view en ambos. Pendiente del alumno: capturas en los README. Sin commit.
- [x] Paso 4: tests Singleton (9 OK, setUp con Logger().limpiar()) + README (UML, captura vacía, explicación __new__).
- [x] Paso 2: tests Builder (14 OK) + README (UML Mermaid, sección captura vacía, "¿Por qué Builder?").
