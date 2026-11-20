/**
 * Modelo de Socio: único lugar que escribe SQL sobre la tabla `socios`.
 * No tiene reglas de negocio: solo guarda y lee datos.
 *
 * SQLite no tiene tipo booleano, así que `bloqueado` se guarda como 0 / 1.
 * La conversión a true / false la hace la vista.
 */

class SocioModel {
  constructor(db) {
    this.db = db;
  }

  listar() {
    return this.db.prepare("SELECT * FROM socios ORDER BY id").all();
  }

  buscarPorId(id) {
    return this.db.prepare("SELECT * FROM socios WHERE id = ?").get(id);
  }

  buscarPorDni(dni) {
    return this.db.prepare("SELECT * FROM socios WHERE dni = ?").get(dni);
  }

  crear({ nombre, dni, email, bloqueado }) {
    const resultado = this.db
      .prepare(`
        INSERT INTO socios (nombre, dni, email, bloqueado)
        VALUES (:nombre, :dni, :email, :bloqueado)
      `)
      .run({ nombre, dni, email, bloqueado: bloqueado ? 1 : 0 });
    return Number(resultado.lastInsertRowid);
  }

  actualizar(id, { nombre, dni, email, bloqueado }) {
    this.db
      .prepare(`
        UPDATE socios
        SET nombre = :nombre, dni = :dni, email = :email, bloqueado = :bloqueado
        WHERE id = :id
      `)
      .run({ id, nombre, dni, email, bloqueado: bloqueado ? 1 : 0 });
  }

  eliminar(id) {
    this.db.prepare("DELETE FROM socios WHERE id = ?").run(id);
  }
}

module.exports = SocioModel;
