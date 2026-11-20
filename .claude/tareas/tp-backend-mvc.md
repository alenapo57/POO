# TP Backend MVC – Biblioteca (Node.js + Express + SQLite)

## Consigna (resumen)
App web o API con Node.js aplicando MVC (el texto pegado perdió partes: lista de capas y tema en blanco).
Endpoints mínimos por entidad: GET /entidad, GET /entidad/:id, POST, PUT /:id, DELETE /:id.
Reglas: socio con 3 préstamos activos no puede pedir; libro sin ejemplares disponibles no se presta;
socio bloqueado no pide; préstamo descuenta un ejemplar; devolución lo suma.
Entrega: código, README, script BD/migraciones, listado de reglas, ejemplos Postman/Insomnia/curl.

## Decisiones (el alumno eligió)
- Tema: Biblioteca. BD: SQLite con node:sqlite (Node 24, sin servidor). Tipo: API REST con Express.
- Carpeta: TP-BackendMVC/ (vacía).

## Decisiones (propuestas, esperando OK)
- Capas: routes -> controllers -> services (reglas) -> models (SQL) ; views = presentadores JSON.
- Entidades: libros, socios, prestamos. CRUD completo en libros y socios.
  prestamos: GET, GET/:id, POST (registrar), PUT /:id/devolucion (devolver), DELETE /:id.
- database/schema.sql + seed.sql + scripts/init-db.js (`npm run db:init`).
- Préstamo y devolución en transacción (BEGIN/COMMIT/ROLLBACK).
- Errores con clase AppError (status HTTP) + middleware de errores.
- Tests: node:test + fetch contra la app en puerto aleatorio con BD en memoria (sin dependencias extra).
- Dependencia única: express.
- Ejemplos: curl en README con respuestas reales + colección Postman exportada.

## Refactor según la documentación de la cátedra (2026-11-20) -> DESCARTADO por el alumno: se deja como está
Doc del profe: src/{controllers, domain, routes, services, dao}, app.js, index.js. Model = domain + services + dao.
Vista = frontend (no está en el backend). Clases del dominio salen del DER y van en domain/. Argumentar "sí, porque".
Diferencias con lo hecho: models/ (SQL) debería ser dao/; no hay domain/ con clases; views/ no corresponde en
backend; server.js debería ser index.js; carpetas extra config/, errors/, utils/.
Propuesta: dao/ (database.js + libroDao/socioDao/prestamoDao que devuelven objetos del dominio), domain/
(Libro, Socio, Prestamo con atributos privados, getters, toJSON), services/ (+ validaciones, AppError),
controllers/ (+ errorHandler), routes/, nombres camelCase como la doc, index.js. Borrar views/, models/,
config/, errors/, utils/. Tests y README actualizados. Comportamiento de la API idéntico (mismos tests).

## Plan
1. Setup: package.json, express, config/database.js, schema.sql, seed.sql, init-db.js.
2. Libros: model, view, service, controller, routes + app.js/server.js + errores.
3. Socios.
4. Préstamos + reglas de negocio.
5. Tests.
6. README + colección Postman + ejemplos curl.
7. Verificación final.

## Progreso
- [x] Análisis
- [x] Plan aprobado
- [x] Paso 1: package.json (express ^5.3.0, scripts con --disable-warning=ExperimentalWarning, engines >=22.13),
  .gitignore (node_modules, *.db), database/schema.sql (CHECKs, FKs, índices) + seed.sql (socio 3 con 3 activos,
  socio 4 bloqueado, libro 4 sin ejemplares), src/config/database.js (abrir, inicializar, enTransaccion),
  scripts/init-db.js (--vacia). Verificado: re-ejecutable, stock coherente, FK y CHECK funcionan.
- [x] Paso 2: Libros completo + errors/ (AppError 400/404/409/422, error-handler, 404 de rutas), views/error.view,
  utils/validaciones (acumula errores), prestamo.model (por ahora solo contarPorLibro), app.js (crearApp(db),
  composition root), server.js (chequea que exista la tabla). Probado con smoke script (scratchpad/smoke.js,
  BD en memoria) 15 casos OK + npm start real con curl OK. Delete libro: 409 si tiene activos o historial.
- [x] Paso 3: Socios (model, service con DNI 7-8 dígitos único + email regex + bloqueado opcional que en PUT
  conserva el valor anterior, view con bloqueado boolean, controller, routes) + prestamoModel.contarPorSocio.
  Smoke 15 casos OK; libros sigue OK.
- [x] Paso 4: Préstamos. prestamo.model (JOIN socio/libro, filtro estado, fechas date('now','localtime')),
  prestamo.service (5 reglas, MAX 3, transacción inyectada como función (fn)=>enTransaccion(db,fn), devolver dos
  veces 409, delete activo 409), view anidada socio/libro, controller, routes con PUT /:id/devolucion.
  Smoke 22 casos OK (stock baja/sube bien). Pendiente: test de rollback de la transacción en el paso 5.
- [x] Paso 5: tests (33 OK): helpers.js (API real en puerto 0 + BD :memory: nueva por test), libros (10),
  socios (9), prestamos (11, una por regla + flujo), prestamo.service (3: rollback al prestar y al devolver,
  uso de la función de transacción). Verificado que sin transacción quedaría un préstamo huérfano (5 -> 6).
- [x] Paso 6: README (cómo ejecutar, arquitectura MVC, ER Mermaid, seed, endpoints, códigos, 13 reglas,
  ejemplos curl con respuestas REALES del servidor, sección Capturas vacía, tests) + postman collection (20
  requests, JSON validado). Hallazgo: curl de Windows con acentos en -d manda mal la codificación (no es la API;
  con --data-binary @archivo funciona) -> nota en README. biblioteca.db re-inicializada al final.
- [x] Paso 7: verificación final OK: npm ci limpio, db:init, 33 tests, 15 endpoints contra servidor real
  (200/201/204), stock coherente al final, sin SQL fuera de models/config (salvo chequeo de tabla en server.js),
  sin req/res en services, links del README OK, node_modules y .db ignorados. Sin commit.
- [x] Capturas (pedido del alumno): 8 PNG en capturas/ generadas con Chrome headless a partir de ejecuciones REALES
  (servidor real + curl real + npm test real), estilo terminal genérico (no imitan Postman). Script en scratchpad
  (capturas.js, pasos.js). Pegadas en README sección Capturas. biblioteca.db re-inicializada al final.
