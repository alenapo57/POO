/**
 * Middlewares de errores de Express.
 *
 * Express 5 captura automáticamente los errores lanzados en los
 * controladores (también los de funciones async) y los manda acá, así que
 * los controladores no necesitan try/catch.
 */

const AppError = require("./app-error");
const { errorView } = require("../views/error.view");

/** Responde 404 cuando ninguna ruta coincide con la URL pedida. */
function rutaNoEncontrada(req, res) {
  res.status(404).json(errorView(`No existe la ruta ${req.method} ${req.originalUrl}`));
}

// Express reconoce un middleware de errores porque recibe 4 parámetros.
// eslint-disable-next-line no-unused-vars
function manejarErrores(error, req, res, next) {
  if (error instanceof AppError) {
    return res.status(error.status).json(errorView(error.message, error.detalles));
  }

  // JSON mal formado en el body (lo detecta express.json()).
  if (error.type === "entity.parse.failed") {
    return res.status(400).json(errorView("El cuerpo de la petición no es un JSON válido."));
  }

  // Cualquier otro error es un bug: se registra en consola y no se le
  // muestran detalles internos al cliente.
  console.error(error);
  return res.status(500).json(errorView("Error interno del servidor."));
}

module.exports = { rutaNoEncontrada, manejarErrores };
