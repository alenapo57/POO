/**
 * Tests del PrestamoService sin pasar por HTTP: verifican que registrar y
 * devolver se ejecutan dentro de una transacción, y que si algo falla a
 * mitad de camino no queda ningún cambio a medias (ROLLBACK).
 */

const { test } = require("node:test");
const assert = require("node:assert/strict");

const { crearBaseDePrueba } = require("./helpers");
const { enTransaccion } = require("../src/config/database");
const LibroModel = require("../src/models/libro.model");
const SocioModel = require("../src/models/socio.model");
const PrestamoModel = require("../src/models/prestamo.model");
const { PrestamoService } = require("../src/services/prestamo.service");

function armarService(db, libroModel = new LibroModel(db)) {
  return new PrestamoService(new PrestamoModel(db), libroModel, new SocioModel(db), (fn) => enTransaccion(db, fn));
}

const contarPrestamos = (db) => db.prepare("SELECT COUNT(*) AS total FROM prestamos").get().total;

test("si falla al descontar el ejemplar, el préstamo no queda registrado (rollback)", () => {
  const db = crearBaseDePrueba();
  const libroModelQueFalla = new LibroModel(db);
  libroModelQueFalla.descontarEjemplar = () => {
    throw new Error("Falla simulada al actualizar el stock");
  };
  const service = armarService(db, libroModelQueFalla);
  const prestamosAntes = contarPrestamos(db);

  assert.throws(() => service.registrar({ socio_id: 1, libro_id: 5 }), /Falla simulada/);

  assert.equal(contarPrestamos(db), prestamosAntes);
  assert.equal(new LibroModel(db).buscarPorId(5).ejemplares_disponibles, 2);
  db.close();
});

test("si falla al sumar el ejemplar, el préstamo sigue activo (rollback)", () => {
  const db = crearBaseDePrueba();
  const libroModelQueFalla = new LibroModel(db);
  libroModelQueFalla.sumarEjemplar = () => {
    throw new Error("Falla simulada al devolver");
  };
  const service = armarService(db, libroModelQueFalla);

  assert.throws(() => service.devolver(1), /Falla simulada/);

  assert.equal(new PrestamoModel(db).buscarPorId(1).estado, "activo");
  db.close();
});

test("registrar y devolver usan la función de transacción recibida", () => {
  const db = crearBaseDePrueba();
  let llamadas = 0;
  const service = new PrestamoService(
    new PrestamoModel(db),
    new LibroModel(db),
    new SocioModel(db),
    (fn) => {
      llamadas++;
      return enTransaccion(db, fn);
    },
  );

  const prestamo = service.registrar({ socio_id: 1, libro_id: 5 });
  service.devolver(prestamo.id);

  assert.equal(llamadas, 2);
  db.close();
});
