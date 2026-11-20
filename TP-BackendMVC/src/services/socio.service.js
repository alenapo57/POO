/**
 * Service de Socios: validaciones y reglas de negocio de los socios.
 *
 * Reglas:
 * - El DNI tiene que tener 7 u 8 dígitos y no se puede repetir.
 * - El email tiene que tener un formato válido.
 * - Un socio nuevo está habilitado (bloqueado = false) salvo que se indique otra cosa.
 * - No se puede eliminar un socio que tiene préstamos registrados.
 */

const AppError = require("../errors/app-error");
const {
  validarId,
  textoObligatorio,
  booleanoOpcional,
  lanzarSiHayErrores,
} = require("../utils/validaciones");

const FORMATO_DNI = /^\d{7,8}$/;
const FORMATO_EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

class SocioService {
  constructor(socioModel, prestamoModel) {
    this.socioModel = socioModel;
    this.prestamoModel = prestamoModel;
  }

  listar() {
    return this.socioModel.listar();
  }

  obtener(idRecibido) {
    const id = validarId(idRecibido);
    const socio = this.socioModel.buscarPorId(id);
    if (!socio) {
      throw AppError.noEncontrado(`No existe el socio con id ${id}.`);
    }
    return socio;
  }

  crear(datos) {
    const socio = this.#validarDatos(datos);
    this.#verificarDniLibre(socio.dni);

    const id = this.socioModel.crear(socio);
    return this.socioModel.buscarPorId(id);
  }

  actualizar(idRecibido, datos) {
    const actual = this.obtener(idRecibido);
    // Si en el PUT no se manda "bloqueado", se mantiene el estado que tenía.
    const socio = this.#validarDatos(datos, actual.bloqueado === 1);
    this.#verificarDniLibre(socio.dni, actual.id);

    this.socioModel.actualizar(actual.id, socio);
    return this.socioModel.buscarPorId(actual.id);
  }

  eliminar(idRecibido) {
    const socio = this.obtener(idRecibido);
    const { activos, total } = this.prestamoModel.contarPorSocio(socio.id);
    if (activos > 0) {
      throw AppError.conflicto(`No se puede eliminar el socio: tiene ${activos} préstamo(s) activo(s).`);
    }
    if (total > 0) {
      throw AppError.conflicto("No se puede eliminar el socio: tiene historial de préstamos.");
    }
    this.socioModel.eliminar(socio.id);
  }

  #validarDatos(datos = {}, bloqueadoPorDefecto = false) {
    const errores = [];
    const socio = {
      nombre: textoObligatorio(datos, "nombre", errores),
      dni: textoObligatorio(datos, "dni", errores),
      email: textoObligatorio(datos, "email", errores),
      bloqueado: booleanoOpcional(datos, "bloqueado", errores, bloqueadoPorDefecto),
    };
    if (socio.dni !== undefined && !FORMATO_DNI.test(socio.dni)) {
      errores.push("El campo 'dni' debe tener 7 u 8 dígitos, sin puntos.");
    }
    if (socio.email !== undefined && !FORMATO_EMAIL.test(socio.email)) {
      errores.push("El campo 'email' no tiene un formato válido.");
    }
    lanzarSiHayErrores(errores);
    return socio;
  }

  #verificarDniLibre(dni, idPropio = null) {
    const existente = this.socioModel.buscarPorDni(dni);
    if (existente && existente.id !== idPropio) {
      throw AppError.conflicto(`Ya existe un socio con el DNI ${dni} (id ${existente.id}).`);
    }
  }
}

module.exports = SocioService;
