/**
 * Controlador de Socios: recibe la petición HTTP, le pide al service que
 * haga el trabajo y responde con la vista correspondiente.
 */

const { socioView, sociosView } = require("../views/socio.view");

class SocioController {
  constructor(socioService) {
    this.socioService = socioService;
  }

  listar = (req, res) => {
    res.json(sociosView(this.socioService.listar()));
  };

  obtener = (req, res) => {
    res.json(socioView(this.socioService.obtener(req.params.id)));
  };

  crear = (req, res) => {
    const socio = this.socioService.crear(req.body);
    res.status(201).json(socioView(socio));
  };

  actualizar = (req, res) => {
    res.json(socioView(this.socioService.actualizar(req.params.id, req.body)));
  };

  eliminar = (req, res) => {
    this.socioService.eliminar(req.params.id);
    res.status(204).end();
  };
}

module.exports = SocioController;
