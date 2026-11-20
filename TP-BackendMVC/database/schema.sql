-- =====================================================================
-- Esquema de la base de datos de la Biblioteca (SQLite)
-- Se ejecuta con: npm run db:init
-- Borra las tablas si ya existen, así se puede volver a correr para
-- empezar de cero.
-- =====================================================================

PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS prestamos;
DROP TABLE IF EXISTS socios;
DROP TABLE IF EXISTS libros;

PRAGMA foreign_keys = ON;

CREATE TABLE libros (
    id                      INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo                  TEXT    NOT NULL,
    autor                   TEXT    NOT NULL,
    isbn                    TEXT    NOT NULL UNIQUE,
    ejemplares_totales      INTEGER NOT NULL CHECK (ejemplares_totales >= 0),
    ejemplares_disponibles  INTEGER NOT NULL CHECK (ejemplares_disponibles >= 0),
    -- Nunca puede haber más ejemplares disponibles que los que tiene la biblioteca
    CHECK (ejemplares_disponibles <= ejemplares_totales)
);

CREATE TABLE socios (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre     TEXT    NOT NULL,
    dni        TEXT    NOT NULL UNIQUE,
    email      TEXT    NOT NULL,
    -- SQLite no tiene tipo booleano: 0 = habilitado, 1 = bloqueado
    bloqueado  INTEGER NOT NULL DEFAULT 0 CHECK (bloqueado IN (0, 1))
);

CREATE TABLE prestamos (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    socio_id          INTEGER NOT NULL REFERENCES socios (id),
    libro_id          INTEGER NOT NULL REFERENCES libros (id),
    fecha_prestamo    TEXT    NOT NULL DEFAULT (date('now')),
    fecha_devolucion  TEXT,
    estado            TEXT    NOT NULL DEFAULT 'activo' CHECK (estado IN ('activo', 'devuelto'))
);

-- Índice para contar rápido los préstamos activos de un socio (regla de los 3 préstamos)
CREATE INDEX idx_prestamos_socio_estado ON prestamos (socio_id, estado);
CREATE INDEX idx_prestamos_libro_estado ON prestamos (libro_id, estado);
