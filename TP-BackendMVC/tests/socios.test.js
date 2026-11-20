const { describe, test, beforeEach, afterEach } = require("node:test");
const assert = require("node:assert/strict");

const { levantarServidorDePrueba } = require("./helpers");

const SOCIO_NUEVO = { nombre: "Sofía López", dni: "42333444", email: "slopez@mail.com" };

describe("API /socios", () => {
  let api;
  beforeEach(async () => { api = await levantarServidorDePrueba(); });
  afterEach(async () => { await api.cerrar(); });

  test("GET /socios lista los socios con bloqueado como booleano", async () => {
    const { status, body } = await api.pedir("GET", "/socios");
    assert.equal(status, 200);
    assert.equal(body.length, 4);
    assert.equal(body[0].bloqueado, false);
    assert.equal(body[3].bloqueado, true);
  });

  test("GET /socios/:id responde 404 si no existe", async () => {
    assert.equal((await api.pedir("GET", "/socios/99")).status, 404);
  });

  test("POST /socios crea un socio habilitado por defecto", async () => {
    const { status, body } = await api.pedir("POST", "/socios", SOCIO_NUEVO);
    assert.equal(status, 201);
    assert.equal(body.bloqueado, false);
  });

  test("POST /socios valida DNI, email y bloqueado", async () => {
    const { status, body } = await api.pedir("POST", "/socios", {
      nombre: "X",
      dni: "12.345.678",
      email: "no-es-mail",
      bloqueado: "si",
    });
    assert.equal(status, 400);
    assert.equal(body.detalles.length, 3);
  });

  test("POST /socios no permite un DNI repetido", async () => {
    const { status } = await api.pedir("POST", "/socios", { ...SOCIO_NUEVO, dni: "35123456" });
    assert.equal(status, 409);
  });

  test("PUT /socios/:id sin 'bloqueado' mantiene el estado anterior", async () => {
    const { body } = await api.pedir("PUT", "/socios/4", {
      nombre: "Martín Sosa",
      dni: "33444555",
      email: "martin.sosa@mail.com",
    });
    assert.equal(body.email, "martin.sosa@mail.com");
    assert.equal(body.bloqueado, true);
  });

  test("PUT /socios/:id permite bloquear y desbloquear", async () => {
    const { body } = await api.pedir("PUT", "/socios/4", {
      nombre: "Martín Sosa",
      dni: "33444555",
      email: "msosa@mail.com",
      bloqueado: false,
    });
    assert.equal(body.bloqueado, false);
  });

  test("DELETE /socios/:id elimina un socio sin préstamos", async () => {
    const creado = await api.pedir("POST", "/socios", SOCIO_NUEVO);
    assert.equal((await api.pedir("DELETE", `/socios/${creado.body.id}`)).status, 204);
  });

  test("DELETE /socios/:id no elimina socios con préstamos", async () => {
    assert.equal((await api.pedir("DELETE", "/socios/3")).status, 409); // activos
    assert.equal((await api.pedir("DELETE", "/socios/1")).status, 409); // historial
  });
});
