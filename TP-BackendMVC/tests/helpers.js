/**
 * Utilidades para los tests: levantan la API real (Express + SQLite) en un
 * puerto libre, con una base de datos EN MEMORIA cargada con el schema y
 * los datos de ejemplo. Cada test arranca con una base nueva, así los
 * tests no dependen unos de otros ni tocan el archivo biblioteca.db.
 */

const crearApp = require("../src/app");
const { abrirBaseDeDatos, inicializarBaseDeDatos } = require("../src/config/database");

function crearBaseDePrueba() {
  const db = abrirBaseDeDatos(":memory:");
  inicializarBaseDeDatos(db);
  return db;
}

async function levantarServidorDePrueba() {
  const db = crearBaseDePrueba();
  const servidor = crearApp(db).listen(0);
  await new Promise((resolve) => servidor.once("listening", resolve));
  const url = `http://localhost:${servidor.address().port}`;

  /** Hace una petición y devuelve { status, body } (body ya parseado si es JSON). */
  async function pedir(metodo, ruta, body) {
    const respuesta = await fetch(url + ruta, {
      method: metodo,
      headers: { "Content-Type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    const texto = await respuesta.text();
    return { status: respuesta.status, body: texto ? JSON.parse(texto) : null };
  }

  async function cerrar() {
    await new Promise((resolve) => servidor.close(resolve));
    db.close();
  }

  return { db, pedir, cerrar };
}

module.exports = { crearBaseDePrueba, levantarServidorDePrueba };
