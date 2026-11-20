/**
 * Vista de Libro: arma el JSON que ve el cliente a partir de la fila de la
 * base de datos. Es la "V" de MVC en una API: decide QUÉ se muestra y CÓMO,
 * sin que el controlador ni el modelo tengan que saberlo.
 */

function libroView(libro) {
  return {
    id: libro.id,
    titulo: libro.titulo,
    autor: libro.autor,
    isbn: libro.isbn,
    ejemplares: {
      totales: libro.ejemplares_totales,
      disponibles: libro.ejemplares_disponibles,
      prestados: libro.ejemplares_totales - libro.ejemplares_disponibles,
    },
  };
}

function librosView(libros) {
  return libros.map(libroView);
}

module.exports = { libroView, librosView };
