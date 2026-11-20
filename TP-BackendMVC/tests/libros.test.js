const { describe, test, beforeEach, afterEach } = require("node:test");
const assert = require("node:assert/strict");

const { levantarServidorDePrueba } = require("./helpers");

const LIBRO_NUEVO = {
  titulo: "Ficciones",
  autor: "Jorge Luis Borges",
  isbn: "9788499089508",
  ejemplares_totales: 2,
};

describe("API /libros", () => {
  let api;
  beforeEach(async () => { api = await levantarServidorDePrueba(); });
  afterEach(async () => { await api.cerrar(); });

  test("GET /libros lista los libros con sus ejemplares", async () => {
    const { status, body } = await api.pedir("GET", "/libros");
    assert.equal(status, 200);
    assert.equal(body.length, 5);
    assert.deepEqual(body[0].ejemplares, { totales: 3, disponibles: 2, prestados: 1 });
  });

  test("GET /libros/:id devuelve un libro", async () => {
    const { status, body } = await api.pedir("GET", "/libros/4");
    assert.equal(status, 200);
    assert.equal(body.titulo, "Rayuela");
  });

  test("GET /libros/:id responde 404 si no existe y 400 si el id no es válido", async () => {
    assert.equal((await api.pedir("GET", "/libros/99")).status, 404);
    assert.equal((await api.pedir("GET", "/libros/abc")).status, 400);
  });

  test("POST /libros crea un libro con todos sus ejemplares disponibles", async () => {
    const { status, body } = await api.pedir("POST", "/libros", LIBRO_NUEVO);
    assert.equal(status, 201);
    assert.equal(body.id, 6);
    assert.deepEqual(body.ejemplares, { totales: 2, disponibles: 2, prestados: 0 });
  });

  test("POST /libros informa todos los campos inválidos juntos", async () => {
    const { status, body } = await api.pedir("POST", "/libros", { titulo: "", ejemplares_totales: -1 });
    assert.equal(status, 400);
    assert.equal(body.detalles.length, 4);
  });

  test("POST /libros no permite un ISBN repetido", async () => {
    const { status } = await api.pedir("POST", "/libros", { ...LIBRO_NUEVO, isbn: "9780307474728" });
    assert.equal(status, 409);
  });

  test("PUT /libros/:id recalcula los disponibles respetando los prestados", async () => {
    // "Cien años de soledad" tiene 3 ejemplares y 1 prestado
    const { status, body } = await api.pedir("PUT", "/libros/1", {
      titulo: "Cien años de soledad",
      autor: "Gabriel García Márquez",
      isbn: "9780307474728",
      ejemplares_totales: 5,
    });
    assert.equal(status, 200);
    assert.deepEqual(body.ejemplares, { totales: 5, disponibles: 4, prestados: 1 });
  });

  test("PUT /libros/:id no deja el total por debajo de los ejemplares prestados", async () => {
    const { status } = await api.pedir("PUT", "/libros/1", {
      titulo: "Cien años de soledad",
      autor: "Gabriel García Márquez",
      isbn: "9780307474728",
      ejemplares_totales: 0,
    });
    assert.equal(status, 422);
  });

  test("DELETE /libros/:id elimina un libro sin préstamos", async () => {
    const creado = await api.pedir("POST", "/libros", LIBRO_NUEVO);
    assert.equal((await api.pedir("DELETE", `/libros/${creado.body.id}`)).status, 204);
    assert.equal((await api.pedir("GET", `/libros/${creado.body.id}`)).status, 404);
  });

  test("DELETE /libros/:id no elimina libros con préstamos activos o con historial", async () => {
    assert.equal((await api.pedir("DELETE", "/libros/1")).status, 409); // préstamo activo
    assert.equal((await api.pedir("DELETE", "/libros/5")).status, 409); // préstamo devuelto
  });
});
