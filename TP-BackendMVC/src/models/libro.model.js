/**
 * Modelo de Libro: único lugar que escribe SQL sobre la tabla `libros`.
 * No tiene reglas de negocio: solo guarda y lee datos.
 *
 * Recibe la conexión a la base por constructor (inyección de
 * dependencias), así los tests le pueden pasar una base en memoria.
 */

class LibroModel {
  constructor(db) {
    this.db = db;
  }

  listar() {
    return this.db.prepare("SELECT * FROM libros ORDER BY id").all();
  }

  buscarPorId(id) {
    return this.db.prepare("SELECT * FROM libros WHERE id = ?").get(id);
  }

  buscarPorIsbn(isbn) {
    return this.db.prepare("SELECT * FROM libros WHERE isbn = ?").get(isbn);
  }

  crear({ titulo, autor, isbn, ejemplares_totales, ejemplares_disponibles }) {
    const resultado = this.db
      .prepare(`
        INSERT INTO libros (titulo, autor, isbn, ejemplares_totales, ejemplares_disponibles)
        VALUES (:titulo, :autor, :isbn, :ejemplares_totales, :ejemplares_disponibles)
      `)
      .run({ titulo, autor, isbn, ejemplares_totales, ejemplares_disponibles });
    return Number(resultado.lastInsertRowid);
  }

  actualizar(id, { titulo, autor, isbn, ejemplares_totales, ejemplares_disponibles }) {
    this.db
      .prepare(`
        UPDATE libros
        SET titulo = :titulo, autor = :autor, isbn = :isbn,
            ejemplares_totales = :ejemplares_totales,
            ejemplares_disponibles = :ejemplares_disponibles
        WHERE id = :id
      `)
      .run({ id, titulo, autor, isbn, ejemplares_totales, ejemplares_disponibles });
  }

  eliminar(id) {
    this.db.prepare("DELETE FROM libros WHERE id = ?").run(id);
  }

  /** Resta un ejemplar disponible (cuando se registra un préstamo). */
  descontarEjemplar(id) {
    this.db
      .prepare("UPDATE libros SET ejemplares_disponibles = ejemplares_disponibles - 1 WHERE id = ?")
      .run(id);
  }

  /** Suma un ejemplar disponible (cuando se devuelve un libro). */
  sumarEjemplar(id) {
    this.db
      .prepare("UPDATE libros SET ejemplares_disponibles = ejemplares_disponibles + 1 WHERE id = ?")
      .run(id);
  }
}

module.exports = LibroModel;
