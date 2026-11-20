/**
 * Arma la aplicación Express: crea los models, services y controllers,
 * los conecta entre sí y registra las rutas.
 *
 * Es el "composition root" del proyecto: el único lugar donde se decide
 * qué objeto recibe cada clase. Recibe la base de datos por parámetro, así
 * el servidor usa el archivo real y los tests una base en memoria.
 */

const express = require("express");

const { enTransaccion } = require("./config/database");
const LibroModel = require("./models/libro.model");
const SocioModel = require("./models/socio.model");
const PrestamoModel = require("./models/prestamo.model");
const LibroService = require("./services/libro.service");
const SocioService = require("./services/socio.service");
const { PrestamoService } = require("./services/prestamo.service");
const LibroController = require("./controllers/libro.controller");
const SocioController = require("./controllers/socio.controller");
const PrestamoController = require("./controllers/prestamo.controller");
const crearLibroRoutes = require("./routes/libro.routes");
const crearSocioRoutes = require("./routes/socio.routes");
const crearPrestamoRoutes = require("./routes/prestamo.routes");
const { rutaNoEncontrada, manejarErrores } = require("./errors/error-handler");

function crearApp(db) {
  // Model
  const libroModel = new LibroModel(db);
  const socioModel = new SocioModel(db);
  const prestamoModel = new PrestamoModel(db);

  // Services (reglas de negocio)
  const libroService = new LibroService(libroModel, prestamoModel);
  const socioService = new SocioService(socioModel, prestamoModel);
  const prestamoService = new PrestamoService(
    prestamoModel,
    libroModel,
    socioModel,
    (fn) => enTransaccion(db, fn),
  );

  // Controllers
  const libroController = new LibroController(libroService);
  const socioController = new SocioController(socioService);
  const prestamoController = new PrestamoController(prestamoService);

  const app = express();
  app.use(express.json());

  app.get("/", (req, res) => {
    res.json({
      nombre: "API Biblioteca",
      recursos: ["/libros", "/socios", "/prestamos"],
    });
  });

  app.use("/libros", crearLibroRoutes(libroController));
  app.use("/socios", crearSocioRoutes(socioController));
  app.use("/prestamos", crearPrestamoRoutes(prestamoController));

  app.use(rutaNoEncontrada);
  app.use(manejarErrores);

  return app;
}

module.exports = crearApp;
