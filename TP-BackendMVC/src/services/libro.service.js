/**
 * Service de Libros: validaciones y reglas de negocio de los libros.
 *
 * Reglas:
 * - Al crear un libro, todos sus ejemplares están disponibles.
 * - El ISBN no se puede repetir.
 * - Al modificar la cantidad total de ejemplares, los disponibles se
 *   recalculan respetando los que están prestados; el total no puede
 *   quedar por debajo de los ejemplares prestados.
 * - No se puede eliminar un libro que tiene préstamos registrados.
 */

const AppError = require("../errors/app-error");
const {
  validarId,
  textoObligatorio,
  enteroNoNegativo,
  lanzarSiHayErrores,
} = require("../utils/validaciones");

class LibroService {
  constructor(libroModel, prestamoModel) {
    this.libroModel = libroModel;
    this.prestamoModel = prestamoModel;
  }

  listar() {
    return this.libroModel.listar();
  }

  obtener(idRecibido) {
    const id = validarId(idRecibido);
    const libro = this.libroModel.buscarPorId(id);
    if (!libro) {
      throw AppError.noEncontrado(`No existe el libro con id ${id}.`);
    }
    return libro;
  }

  crear(datos) {
    const libro = this.#validarDatos(datos);
    this.#verificarIsbnLibre(libro.isbn);

    const id = this.libroModel.crear({ ...libro, ejemplares_disponibles: libro.ejemplares_totales });
    return this.libroModel.buscarPorId(id);
  }

  actualizar(idRecibido, datos) {
    const actual = this.obtener(idRecibido);
    const libro = this.#validarDatos(datos);
    this.#verificarIsbnLibre(libro.isbn, actual.id);

    const prestados = actual.ejemplares_totales - actual.ejemplares_disponibles;
    if (libro.ejemplares_totales < prestados) {
      throw AppError.reglaDeNegocio(
        `No se puede dejar el libro con ${libro.ejemplares_totales} ejemplares: hay ${prestados} prestados.`,
      );
    }

    this.libroModel.actualizar(actual.id, {
      ...libro,
      ejemplares_disponibles: libro.ejemplares_totales - prestados,
    });
    return this.libroModel.buscarPorId(actual.id);
  }

  eliminar(idRecibido) {
    const libro = this.obtener(idRecibido);
    const { activos, total } = this.prestamoModel.contarPorLibro(libro.id);
    if (activos > 0) {
      throw AppError.conflicto(`No se puede eliminar el libro: tiene ${activos} préstamo(s) activo(s).`);
    }
    if (total > 0) {
      throw AppError.conflicto("No se puede eliminar el libro: tiene historial de préstamos.");
    }
    this.libroModel.eliminar(libro.id);
  }

  #validarDatos(datos = {}) {
    const errores = [];
    const libro = {
      titulo: textoObligatorio(datos, "titulo", errores),
      autor: textoObligatorio(datos, "autor", errores),
      isbn: textoObligatorio(datos, "isbn", errores),
      ejemplares_totales: enteroNoNegativo(datos, "ejemplares_totales", errores),
    };
    lanzarSiHayErrores(errores);
    return libro;
  }

  #verificarIsbnLibre(isbn, idPropio = null) {
    const existente = this.libroModel.buscarPorIsbn(isbn);
    if (existente && existente.id !== idPropio) {
      throw AppError.conflicto(`Ya existe un libro con el ISBN ${isbn} (id ${existente.id}).`);
    }
  }
}

module.exports = LibroService;
