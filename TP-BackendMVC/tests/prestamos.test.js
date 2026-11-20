/**
 * Tests de /prestamos: un test por cada regla de negocio de la consigna,
 * más los casos de error y un flujo completo.
 *
 * Datos de ejemplo (database/seed.sql):
 *   socio 1 Federico (habilitado, sin préstamos activos)
 *   socio 3 Lucía    (ya tiene 3 préstamos activos)
 *   socio 4 Martín   (bloqueado)
 *   libro 4 Rayuela  (0 ejemplares disponibles)
 *   libro 5 El túnel (2 ejemplares disponibles)
 */

const { describe, test, beforeEach, afterEach } = require("node:test");
const assert = require("node:assert/strict");

const { levantarServidorDePrueba } = require("./helpers");

describe("API /prestamos - reglas de negocio", () => {
  let api;
  beforeEach(async () => { api = await levantarServidorDePrueba(); });
  afterEach(async () => { await api.cerrar(); });

  const disponibles = async (libroId) => (await api.pedir("GET", `/libros/${libroId}`)).body.ejemplares.disponibles;

  test("Regla 1: un socio bloqueado no puede pedir préstamos", async () => {
    const { status, body } = await api.pedir("POST", "/prestamos", { socio_id: 4, libro_id: 5 });
    assert.equal(status, 422);
    assert.match(body.error, /bloqueado/);
    assert.equal(await disponibles(5), 2); // no se tocó el stock
  });

  test("Regla 2: un socio con 3 préstamos activos no puede pedir otro", async () => {
    const { status, body } = await api.pedir("POST", "/prestamos", { socio_id: 3, libro_id: 5 });
    assert.equal(status, 422);
    assert.match(body.error, /3 préstamos activos/);
  });

  test("Regla 2: al devolver un libro, el socio vuelve a poder pedir", async () => {
    await api.pedir("PUT", "/prestamos/1/devolucion");
    const { status } = await api.pedir("POST", "/prestamos", { socio_id: 3, libro_id: 5 });
    assert.equal(status, 201);
  });

  test("Regla 3: no se puede prestar un libro sin ejemplares disponibles", async () => {
    const { status, body } = await api.pedir("POST", "/prestamos", { socio_id: 1, libro_id: 4 });
    assert.equal(status, 422);
    assert.match(body.error, /no tiene ejemplares disponibles/);
  });

  test("Regla 4: registrar un préstamo descuenta un ejemplar disponible", async () => {
    const { status, body } = await api.pedir("POST", "/prestamos", { socio_id: 1, libro_id: 5 });
    assert.equal(status, 201);
    assert.equal(body.estado, "activo");
    assert.deepEqual(body.socio, { id: 1, nombre: "Federico Gómez" });
    assert.equal(await disponibles(5), 1);
  });

  test("Regla 5: devolver un libro aumenta el stock disponible", async () => {
    const prestamo = (await api.pedir("POST", "/prestamos", { socio_id: 1, libro_id: 5 })).body;
    const { status, body } = await api.pedir("PUT", `/prestamos/${prestamo.id}/devolucion`);
    assert.equal(status, 200);
    assert.equal(body.estado, "devuelto");
    assert.notEqual(body.fecha_devolucion, null);
    assert.equal(await disponibles(5), 2);
  });

  test("un préstamo ya devuelto no se puede devolver de nuevo", async () => {
    const { status } = await api.pedir("PUT", "/prestamos/5/devolucion");
    assert.equal(status, 409);
  });

  test("no se puede eliminar un préstamo activo, sí uno devuelto", async () => {
    assert.equal((await api.pedir("DELETE", "/prestamos/1")).status, 409);
    assert.equal((await api.pedir("DELETE", "/prestamos/5")).status, 204);
  });

  test("responde 404 si el socio o el libro no existen y 400 si faltan datos", async () => {
    assert.equal((await api.pedir("POST", "/prestamos", { socio_id: 99, libro_id: 5 })).status, 404);
    assert.equal((await api.pedir("POST", "/prestamos", { socio_id: 1, libro_id: 99 })).status, 404);
    assert.equal((await api.pedir("POST", "/prestamos", { socio_id: "1" })).status, 400);
  });

  test("GET /prestamos permite filtrar por estado", async () => {
    const activos = await api.pedir("GET", "/prestamos?estado=activo");
    assert.equal(activos.body.length, 4);
    assert.ok(activos.body.every((p) => p.estado === "activo"));
    assert.equal((await api.pedir("GET", "/prestamos?estado=perdido")).status, 400);
  });

  test("flujo completo: se prestan todos los ejemplares y el siguiente pedido se rechaza", async () => {
    assert.equal((await api.pedir("POST", "/prestamos", { socio_id: 1, libro_id: 5 })).status, 201);
    assert.equal((await api.pedir("POST", "/prestamos", { socio_id: 2, libro_id: 5 })).status, 201);
    assert.equal(await disponibles(5), 0);
    assert.equal((await api.pedir("POST", "/prestamos", { socio_id: 1, libro_id: 5 })).status, 422);
  });
});
