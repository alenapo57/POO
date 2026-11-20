/**
 * Vista de Préstamo: arma el JSON que ve el cliente, agrupando los datos
 * del socio y del libro en vez de devolver solo sus ids.
 */

function prestamoView(prestamo) {
  return {
    id: prestamo.id,
    estado: prestamo.estado,
    fecha_prestamo: prestamo.fecha_prestamo,
    fecha_devolucion: prestamo.fecha_devolucion,
    socio: { id: prestamo.socio_id, nombre: prestamo.socio_nombre },
    libro: { id: prestamo.libro_id, titulo: prestamo.libro_titulo },
  };
}

function prestamosView(prestamos) {
  return prestamos.map(prestamoView);
}

module.exports = { prestamoView, prestamosView };
