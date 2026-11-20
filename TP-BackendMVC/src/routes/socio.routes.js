/**
 * Rutas de Socios: asocia cada URL + método HTTP con un método del controlador.
 */

const { Router } = require("express");

function crearSocioRoutes(socioController) {
  const router = Router();

  router.get("/", socioController.listar);
  router.get("/:id", socioController.obtener);
  router.post("/", socioController.crear);
  router.put("/:id", socioController.actualizar);
  router.delete("/:id", socioController.eliminar);

  return router;
}

module.exports = crearSocioRoutes;
