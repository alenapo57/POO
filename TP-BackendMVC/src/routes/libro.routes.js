/**
 * Rutas de Libros: asocia cada URL + método HTTP con un método del controlador.
 */

const { Router } = require("express");

function crearLibroRoutes(libroController) {
  const router = Router();

  router.get("/", libroController.listar);
  router.get("/:id", libroController.obtener);
  router.post("/", libroController.crear);
  router.put("/:id", libroController.actualizar);
  router.delete("/:id", libroController.eliminar);

  return router;
}

module.exports = crearLibroRoutes;
