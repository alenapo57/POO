/**
 * Vista de errores: todas las respuestas de error de la API tienen el
 * mismo formato JSON.
 *   { "error": "mensaje", "detalles": ["...", "..."] }
 */

function errorView(mensaje, detalles) {
  const respuesta = { error: mensaje };
  if (detalles && detalles.length > 0) {
    respuesta.detalles = detalles;
  }
  return respuesta;
}

module.exports = { errorView };
