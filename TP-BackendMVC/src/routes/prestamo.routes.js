/**
 * Rutas de Préstamos.
 *
 * La devolución usa PUT /prestamos/:id/devolucion: no se edita el préstamo
 * con datos libres, sino que se registra una acción concreta (devolver),
 * que además modifica el stock del libro.
 */

const { Router } = require("express");

function crearPrestamoRoutes(prestamoController) {
  const router = Router();

  router.get("/", prestamoController.listar);
  router.get("/:id", prestamoController.obtener);
  router.post("/", prestamoController.registrar);
  router.put("/:id/devolucion", prestamoController.devolver);
  router.delete("/:id", prestamoController.eliminar);

  return router;
}

module.exports = crearPrestamoRoutes;
