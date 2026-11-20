/**
 * Controlador de Libros: recibe la petición HTTP, le pide al service que
 * haga el trabajo y responde con la vista correspondiente.
 *
 * No tiene reglas de negocio ni SQL. Si el service lanza un AppError,
 * Express lo manda al middleware de errores (no hace falta try/catch).
 */

const { libroView, librosView } = require("../views/libro.view");

class LibroController {
  constructor(libroService) {
    this.libroService = libroService;
  }

  listar = (req, res) => {
    res.json(librosView(this.libroService.listar()));
  };

  obtener = (req, res) => {
    res.json(libroView(this.libroService.obtener(req.params.id)));
  };

  crear = (req, res) => {
    const libro = this.libroService.crear(req.body);
    res.status(201).json(libroView(libro));
  };

  actualizar = (req, res) => {
    res.json(libroView(this.libroService.actualizar(req.params.id, req.body)));
  };

  eliminar = (req, res) => {
    this.libroService.eliminar(req.params.id);
    res.status(204).end();
  };
}

module.exports = LibroController;
