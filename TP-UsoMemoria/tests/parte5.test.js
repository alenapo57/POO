const { test } = require("node:test");
const assert = require("node:assert/strict");

const { Config, Servidor, ApiClient, Logger } = require("../src/parte5_config_singleton.js");

// Config es única para todo el proceso (también entre tests), así que cada
// test configura explícitamente los valores que necesita.

test("obtenerInstancia() devuelve siempre la misma instancia", () => {
  assert.equal(Config.obtenerInstancia(), Config.obtenerInstancia());
});

test("new Config() también devuelve la misma instancia", () => {
  assert.equal(new Config(), new Config());
  assert.equal(new Config(), Config.obtenerInstancia());
});

test("todos los objetos que la usan comparten la misma Config", () => {
  const servidor = new Servidor();
  const api = new ApiClient();
  const logger = new Logger();
  assert.equal(servidor.config, api.config);
  assert.equal(api.config, logger.config);
});

test("un cambio de configuración lo ven todos los objetos", () => {
  const servidor = new Servidor();
  const api = new ApiClient();

  Config.obtenerInstancia().configurar({ url: "https://api.mibanco.com", port: 8080 });

  assert.equal(servidor.iniciar(), "Servidor escuchando en https://api.mibanco.com:8080");
  assert.equal(api.get("/usuarios"), "GET https://api.mibanco.com:8080/usuarios");
});

test("configurar() cambia solo los valores recibidos", () => {
  const config = Config.obtenerInstancia().configurar({ url: "http://localhost", port: 3000 });
  config.configurar({ port: 5000 });
  assert.equal(config.url, "http://localhost");
  assert.equal(config.port, 5000);
});

test("configurar() rechaza puertos inválidos", () => {
  const config = Config.obtenerInstancia();
  assert.throws(() => config.configurar({ port: 0 }));
  assert.throws(() => config.configurar({ port: 70000 }));
  assert.throws(() => config.configurar({ port: "8080" }));
});

test("la instancia guardada no es accesible desde afuera", () => {
  assert.deepEqual(Object.keys(Config), []);
  assert.equal(Config.instancia, undefined);
});
