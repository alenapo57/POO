/**
 * PARTE 5 - Desafío: Config como Singleton.
 *
 * Config guarda la configuración de la aplicación (url y port) y solo
 * puede existir UNA instancia: todos los objetos que la usan comparten el
 * mismo objeto en el heap, en vez de tener cada uno su propia copia.
 *
 * Cómo se logra en JavaScript:
 * - La única instancia se guarda en un campo ESTÁTICO y PRIVADO
 *   (`static #instancia`): pertenece a la clase, no a cada objeto, y no se
 *   puede tocar desde afuera.
 * - Si el constructor ya se ejecutó una vez, en lugar de inicializar un
 *   objeto nuevo devuelve la instancia guardada. En JavaScript, si un
 *   constructor hace `return` de un objeto, `new` devuelve ESE objeto.
 *   Así, aunque alguien escriba `new Config()`, recibe siempre la misma.
 * - Config.obtenerInstancia() es la forma recomendada de pedirla.
 *
 * Se corre con:  node src/parte5_config_singleton.js
 */

class Config {
  static #instancia = null;

  constructor() {
    if (Config.#instancia !== null) {
      return Config.#instancia;
    }
    this.url = "http://localhost";
    this.port = 3000;
    Config.#instancia = this;
  }

  static obtenerInstancia() {
    return new Config();
  }

  /** Cambia solo los valores recibidos, validando el puerto. */
  configurar({ url, port } = {}) {
    if (port !== undefined) {
      if (!Number.isInteger(port) || port < 1 || port > 65535) {
        throw new Error(`Puerto inválido: ${port}. Debe ser un entero entre 1 y 65535.`);
      }
      this.port = port;
    }
    if (url !== undefined) {
      this.url = url;
    }
    return this;
  }

  get direccion() {
    return `${this.url}:${this.port}`;
  }
}

// --- Distintas partes de la aplicación que usan la configuración ---

class Servidor {
  constructor() {
    this.config = Config.obtenerInstancia();
  }

  iniciar() {
    return `Servidor escuchando en ${this.config.direccion}`;
  }
}

class ApiClient {
  constructor() {
    this.config = Config.obtenerInstancia();
  }

  get(ruta) {
    return `GET ${this.config.direccion}${ruta}`;
  }
}

class Logger {
  constructor() {
    // Aunque se use `new Config()` en vez de obtenerInstancia(), se recibe la misma instancia.
    this.config = new Config();
  }

  registrar(mensaje) {
    return `[${this.config.direccion}] ${mensaje}`;
  }
}

function main() {
  console.log("=".repeat(65));
  console.log("PARTE 5 - Desafío: Config (Singleton)");
  console.log("=".repeat(65));

  const servidor = new Servidor();
  const api = new ApiClient();
  const logger = new Logger();

  console.log("\n> Valores por defecto:");
  console.log(`  ${servidor.iniciar()}`);
  console.log(`  ${api.get("/usuarios")}`);
  console.log(`  ${logger.registrar("Aplicación iniciada")}`);

  // Se cambia la configuración desde UN solo lugar...
  Config.obtenerInstancia().configurar({ url: "https://api.mibanco.com", port: 8080 });

  // ...y todos los objetos ven el cambio, porque comparten la misma instancia.
  console.log("\n> Después de configurar({ url: 'https://api.mibanco.com', port: 8080 }):");
  console.log(`  ${servidor.iniciar()}`);
  console.log(`  ${api.get("/usuarios")}`);
  console.log(`  ${logger.registrar("Configuración actualizada")}`);

  console.log("\n> ¿Todos usan la misma instancia?");
  console.log(`  servidor.config === api.config    -> ${servidor.config === api.config}`);
  console.log(`  api.config === logger.config      -> ${api.config === logger.config}`);
  console.log(`  new Config() === new Config()     -> ${new Config() === new Config()}`);
}

if (require.main === module) {
  main();
}

module.exports = { Config, Servidor, ApiClient, Logger };
