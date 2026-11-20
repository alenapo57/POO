/**
 * Modelo de Préstamo: único lugar que escribe SQL sobre la tabla `prestamos`.
 * No tiene reglas de negocio: solo guarda y lee datos.
 *
 * Las consultas de lectura hacen JOIN con socios y libros para devolver
 * también el nombre del socio y el título del libro.
 */

const SELECT_CON_DETALLE = `
  SELECT p.*, s.nombre AS socio_nombre, l.titulo AS libro_titulo
  FROM prestamos p
  JOIN socios s ON s.id = p.socio_id
  JOIN libros l ON l.id = p.libro_id
`;

class PrestamoModel {
  constructor(db) {
    this.db = db;
  }

  /** Lista los préstamos; si se pasa `estado`, solo los de ese estado. */
  listar({ estado } = {}) {
    if (estado) {
      return this.db.prepare(`${SELECT_CON_DETALLE} WHERE p.estado = ? ORDER BY p.id`).all(estado);
    }
    return this.db.prepare(`${SELECT_CON_DETALLE} ORDER BY p.id`).all();
  }

  buscarPorId(id) {
    return this.db.prepare(`${SELECT_CON_DETALLE} WHERE p.id = ?`).get(id);
  }

  crear({ socio_id, libro_id }) {
    const resultado = this.db
      .prepare(`
        INSERT INTO prestamos (socio_id, libro_id, fecha_prestamo, estado)
        VALUES (?, ?, date('now', 'localtime'), 'activo')
      `)
      .run(socio_id, libro_id);
    return Number(resultado.lastInsertRowid);
  }

  marcarDevuelto(id) {
    this.db
      .prepare(`
        UPDATE prestamos
        SET estado = 'devuelto', fecha_devolucion = date('now', 'localtime')
        WHERE id = ?
      `)
      .run(id);
  }

  eliminar(id) {
    this.db.prepare("DELETE FROM prestamos WHERE id = ?").run(id);
  }

  /** Cuenta los préstamos de un libro: { activos, total }. */
  contarPorLibro(libroId) {
    return this.db
      .prepare(`
        SELECT COUNT(*) AS total,
               COALESCE(SUM(CASE WHEN estado = 'activo' THEN 1 ELSE 0 END), 0) AS activos
        FROM prestamos WHERE libro_id = ?
      `)
      .get(libroId);
  }

  /** Cuenta los préstamos de un socio: { activos, total }. */
  contarPorSocio(socioId) {
    return this.db
      .prepare(`
        SELECT COUNT(*) AS total,
               COALESCE(SUM(CASE WHEN estado = 'activo' THEN 1 ELSE 0 END), 0) AS activos
        FROM prestamos WHERE socio_id = ?
      `)
      .get(socioId);
  }
}

module.exports = PrestamoModel;
