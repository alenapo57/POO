/**
 * Service de Préstamos: acá están las REGLAS DE NEGOCIO principales del TP.
 *
 * Al registrar un préstamo:
 *   1. Un socio bloqueado no puede pedir préstamos.
 *   2. Un socio no puede pedir un libro si ya tiene 3 préstamos activos.
 *   3. No se puede prestar un libro que no tenga ejemplares disponibles.
 *   4. Cuando se registra un préstamo, se descuenta un ejemplar disponible.
 *
 * Al devolver un libro:
 *   5. Se aumenta el stock disponible.
 *   - Un préstamo ya devuelto no se puede devolver de nuevo.
 *
 * Además:
 *   - No se puede eliminar un préstamo activo (primero hay que devolverlo),
 *     para no perder el ejemplar descontado.
 *
 * Registrar y devolver se ejecutan dentro de una TRANSACCIÓN: o se guardan
 * el préstamo y el cambio de stock juntos, o no se guarda ninguno de los dos.
 */

const AppError = require("../errors/app-error");
const { validarId, lanzarSiHayErrores } = require("../utils/validaciones");

const MAX_PRESTAMOS_ACTIVOS = 3;
const ESTADOS_VALIDOS = ["activo", "devuelto"];

class PrestamoService {
  /**
   * @param transaccion función que recibe un callback y lo ejecuta dentro de
   *   una transacción de la base de datos (ver config/database.js).
   */
  constructor(prestamoModel, libroModel, socioModel, transaccion) {
    this.prestamoModel = prestamoModel;
    this.libroModel = libroModel;
    this.socioModel = socioModel;
    this.transaccion = transaccion;
  }

  listar({ estado } = {}) {
    if (estado !== undefined && !ESTADOS_VALIDOS.includes(estado)) {
      throw AppError.datosInvalidos(`El filtro 'estado' debe ser uno de: ${ESTADOS_VALIDOS.join(", ")}.`);
    }
    return this.prestamoModel.listar({ estado });
  }

  obtener(idRecibido) {
    const id = validarId(idRecibido);
    const prestamo = this.prestamoModel.buscarPorId(id);
    if (!prestamo) {
      throw AppError.noEncontrado(`No existe el préstamo con id ${id}.`);
    }
    return prestamo;
  }

  registrar(datos = {}) {
    const { socioId, libroId } = this.#validarDatos(datos);

    return this.transaccion(() => {
      const socio = this.socioModel.buscarPorId(socioId);
      if (!socio) {
        throw AppError.noEncontrado(`No existe el socio con id ${socioId}.`);
      }
      const libro = this.libroModel.buscarPorId(libroId);
      if (!libro) {
        throw AppError.noEncontrado(`No existe el libro con id ${libroId}.`);
      }

      // Regla 1: socio bloqueado
      if (socio.bloqueado === 1) {
        throw AppError.reglaDeNegocio(`El socio ${socio.nombre} está bloqueado y no puede pedir préstamos.`);
      }

      // Regla 2: máximo de préstamos activos
      const { activos } = this.prestamoModel.contarPorSocio(socio.id);
      if (activos >= MAX_PRESTAMOS_ACTIVOS) {
        throw AppError.reglaDeNegocio(
          `El socio ${socio.nombre} ya tiene ${activos} préstamos activos (máximo ${MAX_PRESTAMOS_ACTIVOS}).`,
        );
      }

      // Regla 3: ejemplares disponibles
      if (libro.ejemplares_disponibles <= 0) {
        throw AppError.reglaDeNegocio(`El libro "${libro.titulo}" no tiene ejemplares disponibles.`);
      }

      // Regla 4: registrar el préstamo y descontar un ejemplar
      const id = this.prestamoModel.crear({ socio_id: socio.id, libro_id: libro.id });
      this.libroModel.descontarEjemplar(libro.id);

      return this.prestamoModel.buscarPorId(id);
    });
  }

  devolver(idRecibido) {
    const prestamo = this.obtener(idRecibido);
    if (prestamo.estado === "devuelto") {
      throw AppError.conflicto(
        `El préstamo ${prestamo.id} ya fue devuelto el ${prestamo.fecha_devolucion}.`,
      );
    }

    return this.transaccion(() => {
      // Regla 5: marcar como devuelto y sumar el ejemplar al stock
      this.prestamoModel.marcarDevuelto(prestamo.id);
      this.libroModel.sumarEjemplar(prestamo.libro_id);
      return this.prestamoModel.buscarPorId(prestamo.id);
    });
  }

  eliminar(idRecibido) {
    const prestamo = this.obtener(idRecibido);
    if (prestamo.estado === "activo") {
      throw AppError.conflicto(
        `No se puede eliminar el préstamo ${prestamo.id} porque está activo: primero hay que registrar la devolución.`,
      );
    }
    this.prestamoModel.eliminar(prestamo.id);
  }

  #validarDatos(datos) {
    const errores = [];
    const socioId = datos.socio_id;
    const libroId = datos.libro_id;
    if (!Number.isInteger(socioId) || socioId <= 0) {
      errores.push("El campo 'socio_id' es obligatorio y debe ser un número entero positivo.");
    }
    if (!Number.isInteger(libroId) || libroId <= 0) {
      errores.push("El campo 'libro_id' es obligatorio y debe ser un número entero positivo.");
    }
    lanzarSiHayErrores(errores);
    return { socioId, libroId };
  }
}

module.exports = { PrestamoService, MAX_PRESTAMOS_ACTIVOS };
