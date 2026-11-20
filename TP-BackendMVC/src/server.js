/**
 * Punto de entrada: abre la base de datos y levanta el servidor HTTP.
 *
 * Uso:  npm start          (o npm run dev para reiniciar al guardar cambios)
 * Puerto: 3000, o el que se indique en la variable de entorno PORT.
 */

const crearApp = require("./app");
const { abrirBaseDeDatos } = require("./config/database");

const PUERTO = Number(process.env.PORT) || 3000;

const db = abrirBaseDeDatos();

const tablaLibros = db
  .prepare("SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'libros'")
  .get();
if (!tablaLibros) {
  console.error("La base de datos está vacía. Primero ejecutá: npm run db:init");
  process.exit(1);
}

const app = crearApp(db);

app.listen(PUERTO, () => {
  console.log(`API Biblioteca escuchando en http://localhost:${PUERTO}`);
});
