/**
 * PARTE 4 - Instancias y duplicación.
 *
 *   const dog1 = new Dog("Rex");
 *   const dog2 = new Dog("Rex");
 *
 * Cada `new` reserva un objeto NUEVO en el heap, aunque los datos sean
 * iguales: dog1 y dog2 son dos perros distintos que se llaman igual.
 *
 * Este archivo muestra:
 *   1. Que dog1 y dog2 son objetos distintos (y que asignar NO copia el objeto).
 *   2. La buena práctica de declarar los métodos en la clase (se guardan una
 *      sola vez en el prototipo y todas las instancias los comparten) en vez
 *      de crearlos dentro del constructor (se duplican en cada instancia).
 *   3. Una fábrica con caché para reutilizar la misma instancia cuando se
 *      pide un perro que ya existe (solo conviene si el objeto no cambia).
 *
 * Se corre con:  node --expose-gc src/parte4_instancias.js
 */

// --- Buena práctica: métodos en la clase (compartidos por el prototipo) ---

class Dog {
  constructor(name) {
    this.name = name;
  }

  ladrar() {
    return `${this.name} dice: ¡Guau!`;
  }
}

// --- Mala práctica: el método se crea de nuevo en cada instancia ---

class DogMetodoDuplicado {
  constructor(name) {
    this.name = name;
    // Cada `new` crea una función nueva y la guarda dentro del objeto:
    // con 1.000 perros hay 1.000 copias de la misma función en memoria.
    this.ladrar = function () {
      return `${this.name} dice: ¡Guau!`;
    };
  }
}

// --- Reutilizar instancias: fábrica con caché ---

class DogFactory {
  constructor() {
    this._cache = new Map();
  }

  /** Devuelve el perro con ese nombre; solo lo crea si todavía no existe. */
  obtener(name) {
    if (!this._cache.has(name)) {
      this._cache.set(name, new Dog(name));
    }
    return this._cache.get(name);
  }

  get cantidadCreados() {
    return this._cache.size;
  }
}

function medirMemoria(ClasePerro, cantidad) {
  limpiarMemoria();
  const antes = process.memoryUsage().heapUsed;

  const perros = new Array(cantidad);
  for (let i = 0; i < cantidad; i++) {
    perros[i] = new ClasePerro("Rex");
  }

  limpiarMemoria();
  const despues = process.memoryUsage().heapUsed;
  if (perros.length !== cantidad) throw new Error("No se crearon todos los perros");
  return despues - antes;
}

function limpiarMemoria() {
  if (typeof global.gc === "function") {
    global.gc();
  }
}

function formatearMB(bytes) {
  return `${(bytes / 1024 / 1024).toFixed(1)} MB`;
}

function main() {
  console.log("=".repeat(65));
  console.log("PARTE 4 - Instancias y duplicación");
  console.log("=".repeat(65));

  const dog1 = new Dog("Rex");
  const dog2 = new Dog("Rex");
  const dog3 = dog1; // NO crea otro perro: copia la referencia (la "flecha" al mismo objeto)

  console.log("\n> Dos `new` con los mismos datos:");
  console.log(`  dog1.name === dog2.name -> ${dog1.name === dog2.name}   (mismo valor)`);
  console.log(`  dog1 === dog2           -> ${dog1 === dog2}  (dos objetos distintos en el heap)`);
  console.log(`  dog1 === dog3           -> ${dog1 === dog3}   (dog3 = dog1 apunta al MISMO objeto)`);

  dog3.name = "Firulais";
  console.log(`  Después de dog3.name = "Firulais": dog1.name -> "${dog1.name}", dog2.name -> "${dog2.name}"`);

  const conDuplicado1 = new DogMetodoDuplicado("Rex");
  const conDuplicado2 = new DogMetodoDuplicado("Rex");
  const conPrototipo1 = new Dog("Rex");
  const conPrototipo2 = new Dog("Rex");

  console.log("\n> ¿Las dos instancias comparten el método ladrar()?");
  console.log(`  Método creado en el constructor: ${conDuplicado1.ladrar === conDuplicado2.ladrar}  (una copia por perro)`);
  console.log(`  Método declarado en la clase:    ${conPrototipo1.ladrar === conPrototipo2.ladrar}   (una sola copia en Dog.prototype)`);

  const cantidad = 1_000_000;
  console.log(`\n> Memoria usada al crear ${cantidad.toLocaleString("es-AR")} perros:`);
  if (typeof global.gc !== "function") {
    console.log("  (correr con --expose-gc para una medición más precisa)");
  }
  const bytesDuplicado = medirMemoria(DogMetodoDuplicado, cantidad);
  const bytesPrototipo = medirMemoria(Dog, cantidad);
  console.log(`  Método en el constructor: ${formatearMB(bytesDuplicado)}`);
  console.log(`  Método en la clase:       ${formatearMB(bytesPrototipo)}`);
  console.log(`  Declarar el método en la clase usa aprox. ${(bytesDuplicado / bytesPrototipo).toFixed(1)} veces menos memoria.`);

  console.log("\n> Fábrica con caché: pedir 'Rex' tres veces y 'Toby' una vez:");
  const fabrica = new DogFactory();
  const a = fabrica.obtener("Rex");
  const b = fabrica.obtener("Rex");
  const c = fabrica.obtener("Rex");
  fabrica.obtener("Toby");
  console.log(`  a === b && b === c -> ${a === b && b === c}`);
  console.log(`  Objetos Dog creados: ${fabrica.cantidadCreados} (en vez de 4)`);
}

if (require.main === module) {
  main();
}

module.exports = { Dog, DogMetodoDuplicado, DogFactory, medirMemoria };
