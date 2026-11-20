/**
 * Controlador de Préstamos: recibe la petición HTTP, le pide al service que
 * haga el trabajo y responde con la vista correspondiente.
 */

const { prestamoView, prestamosView } = require("../views/prestamo.view");

class PrestamoController {
  constructor(prestamoService) {
    this.prestamoService = prestamoService;
  }

  /** GET /prestamos  (opcional: ?estado=activo | ?estado=devuelto) */
  listar = (req, res) => {
    res.json(prestamosView(this.prestamoService.listar({ estado: req.query.estado })));
  };

  obtener = (req, res) => {
    res.json(prestamoView(this.prestamoService.obtener(req.params.id)));
  };

  /** POST /prestamos  { "socio_id": 1, "libro_id": 2 } */
  registrar = (req, res) => {
    const prestamo = this.prestamoService.registrar(req.body);
    res.status(201).json(prestamoView(prestamo));
  };

  /** PUT /prestamos/:id/devolucion */
  devolver = (req, res) => {
    res.json(prestamoView(this.prestamoService.devolver(req.params.id)));
  };

  eliminar = (req, res) => {
    this.prestamoService.eliminar(req.params.id);
    res.status(204).end();
  };
}

module.exports = PrestamoController;
