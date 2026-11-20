/**
 * Error "esperado" de la aplicación: lleva el código HTTP con el que se
 * tiene que responder. Los services lanzan estos errores cuando algo no
 * cumple una validación o una regla de negocio, y el middleware de
 * errores (error-handler.js) los convierte en la respuesta JSON.
 *
 * Así los services no saben nada de Express ni de `res.status(...)`.
 */

class AppError extends Error {
  constructor(status, mensaje, detalles = undefined) {
    super(mensaje);
    this.name = "AppError";
    this.status = status;
    this.detalles = detalles;
  }

  /** 400: los datos enviados no son válidos (falta un campo, tipo incorrecto...). */
  static datosInvalidos(mensaje, detalles) {
    return new AppError(400, mensaje, detalles);
  }

  /** 404: el recurso pedido no existe. */
  static noEncontrado(mensaje) {
    return new AppError(404, mensaje);
  }

  /** 409: choca con el estado actual de los datos (ISBN repetido, tiene préstamos...). */
  static conflicto(mensaje) {
    return new AppError(409, mensaje);
  }

  /** 422: los datos son válidos pero una regla de negocio no lo permite. */
  static reglaDeNegocio(mensaje) {
    return new AppError(422, mensaje);
  }
}

module.exports = AppError;
