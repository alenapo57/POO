-- =====================================================================
-- Datos de ejemplo para probar la API.
-- Pensados para que se puedan probar todas las reglas de negocio:
--   * Lucía Romero (socio 3) ya tiene 3 préstamos activos.
--   * Martín Sosa (socio 4) está bloqueado.
--   * "Rayuela" (libro 4) no tiene ejemplares disponibles.
-- Los ejemplares_disponibles ya tienen descontados los préstamos activos.
-- =====================================================================

INSERT INTO libros (id, titulo, autor, isbn, ejemplares_totales, ejemplares_disponibles) VALUES
    (1, 'Cien años de soledad',        'Gabriel García Márquez', '9780307474728', 3, 2),
    (2, 'El Aleph',                    'Jorge Luis Borges',      '9788499089515', 2, 1),
    (3, 'Martín Fierro',               'José Hernández',         '9789500300337', 4, 3),
    (4, 'Rayuela',                     'Julio Cortázar',         '9788437604572', 1, 0),
    (5, 'El túnel',                    'Ernesto Sabato',         '9788432217708', 2, 2);

INSERT INTO socios (id, nombre, dni, email, bloqueado) VALUES
    (1, 'Federico Gómez',  '35123456', 'fgomez@mail.com',  0),
    (2, 'Laura Fernández', '28987654', 'lfernandez@mail.com', 0),
    (3, 'Lucía Romero',    '40111222', 'lromero@mail.com',  0),
    (4, 'Martín Sosa',     '33444555', 'msosa@mail.com',    1);

INSERT INTO prestamos (id, socio_id, libro_id, fecha_prestamo, fecha_devolucion, estado) VALUES
    -- Préstamos activos de Lucía Romero (llega al límite de 3)
    (1, 3, 1, '2026-11-02', NULL, 'activo'),
    (2, 3, 2, '2026-11-05', NULL, 'activo'),
    (3, 3, 3, '2026-11-10', NULL, 'activo'),
    -- Rayuela prestado a Laura Fernández (por eso no tiene ejemplares)
    (4, 2, 4, '2026-11-12', NULL, 'activo'),
    -- Un préstamo ya devuelto (historial)
    (5, 1, 5, '2026-10-01', '2026-10-15', 'devuelto');
