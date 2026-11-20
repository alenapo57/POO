/**
 * Conexión a la base de datos SQLite.
 *
 * Se usa el módulo `node:sqlite` que ya viene incluido en Node.js (no hace
 * falta instalar ningún paquete ni servidor de base de datos): toda la
 * base es un único archivo, `biblioteca.db`.
 */

const fs = require("node:fs");
const path = require("node:path");
const { DatabaseSync } = require("node:sqlite");

const RUTA_POR_DEFECTO = path.join(__dirname, "..", "..", "biblioteca.db");
const CARPETA_SQL = path.join(__dirname, "..", "..", "database");

/**
 * Abre la base de datos. Con ":memory:" se crea una base temporal en
 * memoria (la usan los tests para no tocar el archivo real).
 */
function abrirBaseDeDatos(ruta = process.env.DB_PATH || RUTA_POR_DEFECTO) {
  const db = new DatabaseSync(ruta);
  // SQLite no controla las claves foráneas si no se le pide explícitamente.
  db.exec("PRAGMA foreign_keys = ON;");
  return db;
}

/** Ejecuta un archivo .sql de la carpeta database/ (schema.sql, seed.sql). */
function ejecutarScript(db, nombreArchivo) {
  const sql = fs.readFileSync(path.join(CARPETA_SQL, nombreArchivo), "utf-8");
  db.exec(sql);
}

/** Crea las tablas y, si se pide, carga los datos de ejemplo. */
function inicializarBaseDeDatos(db, { conDatosDeEjemplo = true } = {}) {
  ejecutarScript(db, "schema.sql");
  if (conDatosDeEjemplo) {
    ejecutarScript(db, "seed.sql");
  }
}

/**
 * Ejecuta `fn` dentro de una transacción: si algo falla, se deshacen
 * todos los cambios (ROLLBACK). Se usa para que un préstamo nunca quede
 * registrado sin descontar el ejemplar, o al revés.
 */
function enTransaccion(db, fn) {
  db.exec("BEGIN");
  try {
    const resultado = fn();
    db.exec("COMMIT");
    return resultado;
  } catch (error) {
    db.exec("ROLLBACK");
    throw error;
  }
}

module.exports = { abrirBaseDeDatos, inicializarBaseDeDatos, enTransaccion, RUTA_POR_DEFECTO };
