# TP Backend MVC – API de Biblioteca

API REST para gestionar una biblioteca (libros, socios y préstamos),
desarrollada con **Node.js + Express + SQLite** aplicando el patrón **MVC**.

## Tecnologías

- **Node.js 22.13 o superior** (probado con Node 24).
- **Express 5**: servidor HTTP y rutas.
- **SQLite** mediante el módulo `node:sqlite`, que ya viene incluido en
  Node.js: no hace falta instalar ningún servidor de base de datos. Toda
  la base es el archivo `biblioteca.db`.
- **node:test** para los tests (incluido en Node.js).

> Node marca `node:sqlite` como experimental y muestra un aviso al
> arrancar. Los scripts de `npm` lo ocultan con
> `--disable-warning=ExperimentalWarning`; no afecta el funcionamiento.

## Cómo ejecutar el proyecto

Desde la carpeta `TP-BackendMVC/`:

```bash
# 1. Instalar dependencias (solo Express)
npm install

# 2. Crear la base de datos con las tablas y los datos de ejemplo
npm run db:init

# 3. Levantar el servidor en http://localhost:3000
npm start
```

Otros comandos:

| Comando | Qué hace |
|---|---|
| `npm run dev` | Levanta el servidor y lo reinicia solo al guardar cambios |
| `npm run db:init` | Recrea la base desde cero (tablas + datos de ejemplo) |
| `npm run db:init -- --vacia` | Recrea la base solo con las tablas, sin datos |
| `npm test` | Corre los tests automáticos |

Para usar otro puerto: variable de entorno `PORT` (por ejemplo `PORT=4000 npm start`).

## Arquitectura MVC

```
TP-BackendMVC/
├── database/
│   ├── schema.sql          # Script de la base: CREATE TABLE libros, socios, prestamos
│   └── seed.sql            # Datos de ejemplo
├── scripts/
│   └── init-db.js          # Ejecuta schema.sql + seed.sql (npm run db:init)
├── src/
│   ├── server.js           # Punto de entrada: abre la base y levanta el servidor
│   ├── app.js              # Arma la app: crea models, services, controllers y rutas
│   ├── config/
│   │   └── database.js     # Conexión SQLite y transacciones
│   ├── routes/             # URL + método HTTP  →  método del controlador
│   ├── controllers/        # Reciben el request, llaman al service y responden con la vista
│   ├── services/           # REGLAS DE NEGOCIO y validaciones
│   ├── models/             # Acceso a datos: las consultas SQL
│   ├── views/              # Arman el JSON de respuesta
│   ├── errors/             # AppError + middleware que convierte errores en respuestas
│   └── utils/
│       └── validaciones.js
├── tests/                  # Tests automáticos (node:test)
└── postman/
    └── biblioteca.postman_collection.json
```

Recorrido de una petición:

```
Cliente ──► routes ──► controller ──► service ──► model ──► SQLite
                           │             │
                           ◄── view ◄────┘   (si algo falla: AppError ──► error-handler ──► JSON de error)
```

| Capa | Responsabilidad | No hace |
|---|---|---|
| **Model** (`models/`) | Lee y escribe en la base (SQL) | Reglas de negocio |
| **View** (`views/`) | Decide qué datos se muestran y con qué forma (JSON) | Consultas ni reglas |
| **Controller** (`controllers/`) | Toma los datos del request, llama al service y elige la vista y el código HTTP | SQL ni reglas |
| **Service** (`services/`) | Validaciones y reglas de negocio | Nada de HTTP (`req`/`res`) ni SQL |
| **Routes** (`routes/`) | Asocia cada URL con su controlador | Lógica |

Como es una API, la **Vista** no es una página HTML sino el JSON de
respuesta: por ejemplo, la vista de libro agrupa los ejemplares y calcula
cuántos están prestados; la vista de socio convierte `bloqueado` de `0/1`
(como lo guarda SQLite) a `true/false`.

`app.js` es el único lugar donde se crean los objetos y se conectan entre
sí (cada clase recibe sus dependencias por constructor). Por eso los tests
pueden armar la misma aplicación con una base de datos en memoria.

## Base de datos

Script completo en [`database/schema.sql`](database/schema.sql).

```mermaid
erDiagram
    SOCIOS ||--o{ PRESTAMOS : pide
    LIBROS ||--o{ PRESTAMOS : "es prestado en"

    LIBROS {
        int id PK
        text titulo
        text autor
        text isbn UK
        int ejemplares_totales
        int ejemplares_disponibles
    }
    SOCIOS {
        int id PK
        text nombre
        text dni UK
        text email
        int bloqueado "0 = no, 1 = si"
    }
    PRESTAMOS {
        int id PK
        int socio_id FK
        int libro_id FK
        text fecha_prestamo
        text fecha_devolucion "NULL si sigue activo"
        text estado "activo | devuelto"
    }
```

Además de las reglas en el código, la base tiene restricciones propias
(`CHECK`, `UNIQUE`, claves foráneas) que impiden datos imposibles aunque
hubiera un error en el código; por ejemplo, más ejemplares disponibles que
totales.

### Datos de ejemplo (`database/seed.sql`)

Están pensados para poder probar cada regla de negocio:

| Socio | Situación |
|---|---|
| 1 – Federico Gómez | Habilitado, sin préstamos activos |
| 2 – Laura Fernández | Tiene prestado "Rayuela" |
| 3 – Lucía Romero | **Ya tiene 3 préstamos activos** |
| 4 – Martín Sosa | **Bloqueado** |

| Libro | Ejemplares (totales / disponibles) |
|---|---|
| 1 – Cien años de soledad | 3 / 2 |
| 2 – El Aleph | 2 / 1 |
| 3 – Martín Fierro | 4 / 3 |
| 4 – Rayuela | **1 / 0 (sin ejemplares)** |
| 5 – El túnel | 2 / 2 |

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/libros` | Lista los libros |
| GET | `/libros/:id` | Obtiene un libro |
| POST | `/libros` | Crea un libro |
| PUT | `/libros/:id` | Modifica un libro |
| DELETE | `/libros/:id` | Elimina un libro |
| GET | `/socios` | Lista los socios |
| GET | `/socios/:id` | Obtiene un socio |
| POST | `/socios` | Crea un socio |
| PUT | `/socios/:id` | Modifica un socio (también para bloquear / desbloquear) |
| DELETE | `/socios/:id` | Elimina un socio |
| GET | `/prestamos` | Lista los préstamos (opcional: `?estado=activo` o `?estado=devuelto`) |
| GET | `/prestamos/:id` | Obtiene un préstamo |
| POST | `/prestamos` | Registra un préstamo |
| PUT | `/prestamos/:id/devolucion` | Registra la devolución de un préstamo |
| DELETE | `/prestamos/:id` | Elimina un préstamo ya devuelto |

Cuerpos (JSON) de los `POST` / `PUT`:

```jsonc
// Libro
{ "titulo": "Ficciones", "autor": "Jorge Luis Borges", "isbn": "9788499089508", "ejemplares_totales": 2 }

// Socio ("bloqueado" es opcional, por defecto false)
{ "nombre": "Sofía López", "dni": "42333444", "email": "slopez@mail.com", "bloqueado": false }

// Préstamo
{ "socio_id": 1, "libro_id": 5 }
```

### Códigos de respuesta

| Código | Cuándo |
|---|---|
| 200 | Consulta o modificación correcta |
| 201 | Recurso creado |
| 204 | Recurso eliminado (sin cuerpo) |
| 400 | Datos inválidos (falta un campo, tipo incorrecto, JSON mal formado) |
| 404 | El recurso o la ruta no existen |
| 409 | Conflicto con los datos existentes (DNI/ISBN repetido, tiene préstamos, ya devuelto) |
| 422 | Una regla de negocio no permite la operación |

Todos los errores tienen el mismo formato:

```json
{ "error": "mensaje", "detalles": ["solo cuando hay varios errores de validación"] }
```

## Reglas de negocio implementadas

Las reglas de préstamos están en [`src/services/prestamo.service.js`](src/services/prestamo.service.js),
numeradas igual que en la consigna.

**Reglas de la consigna:**

1. Un socio bloqueado no puede pedir préstamos. → `422`
2. Un socio no puede pedir un libro si ya tiene 3 préstamos activos. → `422`
3. No se puede prestar un libro que no tenga ejemplares disponibles. → `422`
4. Cuando se registra un préstamo, se descuenta un ejemplar disponible.
5. Cuando se devuelve un libro, se aumenta el stock disponible.

Registrar y devolver un préstamo se ejecutan dentro de una **transacción**:
el préstamo y el cambio de stock se guardan juntos o no se guarda ninguno.

**Reglas adicionales:**

6. Un préstamo ya devuelto no se puede devolver de nuevo. → `409`
7. No se puede eliminar un préstamo activo (primero hay que devolverlo). → `409`
8. No se puede eliminar un libro ni un socio que tengan préstamos registrados (activos o en el historial). → `409`
9. El ISBN de un libro y el DNI de un socio no se pueden repetir. → `409`
10. Al modificar los ejemplares totales de un libro, los disponibles se recalculan respetando los prestados, y el total no puede quedar por debajo de los prestados. → `422`
11. Al crear un libro, todos sus ejemplares están disponibles.
12. El DNI debe tener 7 u 8 dígitos y el email un formato válido. → `400`
13. Un socio nuevo está habilitado salvo que se indique lo contrario; en un `PUT`, si no se envía `bloqueado`, se mantiene el estado anterior.

## Ejemplos de prueba con curl

Respuestas reales obtenidas con la base recién inicializada (`npm run db:init`).
También se puede importar la colección [`postman/biblioteca.postman_collection.json`](postman/biblioteca.postman_collection.json)
en Postman o Insomnia, que tiene todos los endpoints y los casos de las reglas de negocio.

> **En Windows:** si el JSON tiene acentos o ñ, `curl` en la terminal puede
> enviarlos mal (llegan como `Sof�a`). Pasa por cómo Windows le entrega el
> texto a `curl`, no por la API. Para esos casos conviene usar Postman o
> mandar el JSON desde un archivo: `curl ... --data-binary @socio.json`.

### Registrar un préstamo descuenta un ejemplar (regla 4)

```bash
curl http://localhost:3000/libros/5
```
```json
{ "id": 5, "titulo": "El túnel", "autor": "Ernesto Sabato", "isbn": "9788432217708",
  "ejemplares": { "totales": 2, "disponibles": 2, "prestados": 0 } }
```

```bash
curl -X POST http://localhost:3000/prestamos -H "Content-Type: application/json" -d '{"socio_id":1,"libro_id":5}'
```
```json
HTTP 201
{ "id": 6, "estado": "activo", "fecha_prestamo": "2026-11-20", "fecha_devolucion": null,
  "socio": { "id": 1, "nombre": "Federico Gómez" },
  "libro": { "id": 5, "titulo": "El túnel" } }
```

```bash
curl http://localhost:3000/libros/5
```
```json
{ "id": 5, "titulo": "El túnel", ...,
  "ejemplares": { "totales": 2, "disponibles": 1, "prestados": 1 } }
```

### Devolver un libro aumenta el stock (regla 5)

```bash
curl -X PUT http://localhost:3000/prestamos/6/devolucion
```
```json
HTTP 200
{ "id": 6, "estado": "devuelto", "fecha_prestamo": "2026-11-20", "fecha_devolucion": "2026-11-20",
  "socio": { "id": 1, "nombre": "Federico Gómez" },
  "libro": { "id": 5, "titulo": "El túnel" } }
```

`GET /libros/5` vuelve a mostrar `"disponibles": 2`. Si se intenta devolver otra vez:

```json
HTTP 409
{ "error": "El préstamo 6 ya fue devuelto el 2026-11-20." }
```

### Socio bloqueado (regla 1)

```bash
curl -X POST http://localhost:3000/prestamos -H "Content-Type: application/json" -d '{"socio_id":4,"libro_id":1}'
```
```json
HTTP 422
{ "error": "El socio Martín Sosa está bloqueado y no puede pedir préstamos." }
```

### Socio con 3 préstamos activos (regla 2)

```bash
curl -X POST http://localhost:3000/prestamos -H "Content-Type: application/json" -d '{"socio_id":3,"libro_id":5}'
```
```json
HTTP 422
{ "error": "El socio Lucía Romero ya tiene 3 préstamos activos (máximo 3)." }
```

### Libro sin ejemplares disponibles (regla 3)

```bash
curl -X POST http://localhost:3000/prestamos -H "Content-Type: application/json" -d '{"socio_id":1,"libro_id":4}'
```
```json
HTTP 422
{ "error": "El libro \"Rayuela\" no tiene ejemplares disponibles." }
```

### CRUD de libros

```bash
curl -X POST http://localhost:3000/libros -H "Content-Type: application/json" -d '{"titulo":"Ficciones","autor":"Jorge Luis Borges","isbn":"9788499089508","ejemplares_totales":2}'
```
```json
HTTP 201
{ "id": 6, "titulo": "Ficciones", "autor": "Jorge Luis Borges", "isbn": "9788499089508",
  "ejemplares": { "totales": 2, "disponibles": 2, "prestados": 0 } }
```

```bash
curl -X PUT http://localhost:3000/libros/6 -H "Content-Type: application/json" -d '{"titulo":"Ficciones","autor":"Jorge Luis Borges","isbn":"9788499089508","ejemplares_totales":3}'
```
```json
HTTP 200
{ "id": 6, "titulo": "Ficciones", "autor": "Jorge Luis Borges", "isbn": "9788499089508",
  "ejemplares": { "totales": 3, "disponibles": 3, "prestados": 0 } }
```

```bash
curl -X DELETE http://localhost:3000/libros/6
```
```
HTTP 204 (sin cuerpo)
```

### Validación de datos

```bash
curl -X POST http://localhost:3000/socios -H "Content-Type: application/json" -d '{"nombre":"X","dni":"12.345.678","email":"no-es-mail"}'
```
```json
HTTP 400
{ "error": "Los datos enviados no son válidos.",
  "detalles": [
    "El campo 'dni' debe tener 7 u 8 dígitos, sin puntos.",
    "El campo 'email' no tiene un formato válido."
  ] }
```

## Capturas

Ejecuciones reales contra la API (servidor levantado con `npm start` sobre
la base recién inicializada), probadas con `curl`.

### Inicializar la base y levantar el servidor

![Inicio](capturas/01-inicio.png)

### CRUD de libros

![CRUD de libros](capturas/02-libros-crud.png)

### CRUD de socios

![CRUD de socios](capturas/03-socios-crud.png)

### Regla 4: registrar un préstamo descuenta un ejemplar

![Préstamo descuenta stock](capturas/04-prestamo-descuenta-stock.png)

### Regla 5: devolver un libro aumenta el stock

![Devolución suma stock](capturas/05-devolucion-suma-stock.png)

### Reglas 1, 2 y 3: préstamos rechazados

![Reglas 1, 2 y 3](capturas/06-reglas-1-2-3.png)

### Validaciones y conflictos

![Validaciones](capturas/07-validaciones.png)

### Tests automáticos

![Tests](capturas/08-tests.png)

## Tests automáticos

```bash
npm test
```

33 tests que levantan la API real con una base de datos en memoria (no
tocan `biblioteca.db`) y le hacen pedidos HTTP:

- `tests/libros.test.js` y `tests/socios.test.js`: los 5 endpoints de cada recurso y sus validaciones.
- `tests/prestamos.test.js`: un test por cada regla de negocio de la consigna y un flujo completo.
- `tests/prestamo.service.test.js`: verifica que, si algo falla a mitad de un préstamo o devolución, la transacción deshace todos los cambios.
