/**
 * Script de inicialización de la base de datos ("migración").
 *
 * Crea (o recrea desde cero) el archivo biblioteca.db con las tablas de
 * database/schema.sql y los datos de ejemplo de database/seed.sql.
 *
 * Uso:
 *   npm run db:init              -> tablas + datos de ejemplo
 *   npm run db:init -- --vacia   -> solo las tablas, sin datos
 */

const { abrirBaseDeDatos, inicializarBaseDeDatos, RUTA_POR_DEFECTO } = require("../src/config/database");

const conDatosDeEjemplo = !process.argv.includes("--vacia");
const ruta = process.env.DB_PATH || RUTA_POR_DEFECTO;

const db = abrirBaseDeDatos(ruta);
inicializarBaseDeDatos(db, { conDatosDeEjemplo });

const contar = (tabla) => db.prepare(`SELECT COUNT(*) AS total FROM ${tabla}`).get().total;

console.log(`Base de datos inicializada en: ${ruta}`);
console.log(`  libros:    ${contar("libros")}`);
console.log(`  socios:    ${contar("socios")}`);
console.log(`  prestamos: ${contar("prestamos")}`);

db.close();
