/**
 * PARTE 3 - Refactor para mejorar el uso de memoria.
 *
 * UserOriginal es la clase de la consigna: guarda el nombre como
 * new String(name), así que cada usuario tiene DOS objetos en el heap
 * (el User y el String que envuelve al nombre).
 *
 * User es la versión refactorizada: guarda el nombre como string
 * primitivo, así que cada usuario es un solo objeto. Además, los strings
 * primitivos iguales ("Ana" y "Ana") pueden compartir el mismo valor en
 * memoria, y se pueden comparar con ===.
 *
 * Se corre con:  node --expose-gc src/parte3_refactor_user.js
 * (--expose-gc permite limpiar la memoria antes de medir, para que la
 * medición sea más precisa; sin esa opción también funciona.)
 */

class UserOriginal {
  constructor(name) {
    this.name = new String(name); // MALA PRÁCTICA: objeto innecesario
  }
}

class User {
  constructor(name) {
    this.name = name; // primitivo: no crea ningún objeto extra
  }
}

/**
 * Crea `cantidad` usuarios con la clase indicada y devuelve cuántos bytes
 * de heap ocupan (aproximado). Se guardan en un array para que el
 * recolector de basura no los borre antes de medir.
 */
function medirMemoria(ClaseUsuario, cantidad) {
  limpiarMemoria();
  const antes = process.memoryUsage().heapUsed;

  const usuarios = new Array(cantidad);
  for (let i = 0; i < cantidad; i++) {
    usuarios[i] = new ClaseUsuario("Ana");
  }

  limpiarMemoria();
  const despues = process.memoryUsage().heapUsed;
  // Se usa el array después de medir para que no se libere antes de tiempo.
  if (usuarios.length !== cantidad) throw new Error("No se crearon todos los usuarios");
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
  console.log("PARTE 3 - Refactor de User");
  console.log("=".repeat(65));

  const original1 = new UserOriginal("Ana");
  const original2 = new UserOriginal("Ana");
  const user1 = new User("Ana");
  const user2 = new User("Ana");

  console.log("\n> Comparando los nombres de dos usuarios llamados 'Ana':");
  console.log(`  Original:      typeof name = ${typeof original1.name}, user1.name === user2.name -> ${original1.name === original2.name}`);
  console.log(`  Refactorizado: typeof name = ${typeof user1.name}, user1.name === user2.name -> ${user1.name === user2.name}`);

  const cantidad = 1_000_000;
  console.log(`\n> Memoria usada al crear ${cantidad.toLocaleString("es-AR")} usuarios llamados 'Ana':`);
  if (typeof global.gc !== "function") {
    console.log("  (correr con --expose-gc para una medición más precisa)");
  }
  const bytesOriginal = medirMemoria(UserOriginal, cantidad);
  const bytesRefactor = medirMemoria(User, cantidad);
  console.log(`  UserOriginal (new String): ${formatearMB(bytesOriginal)}`);
  console.log(`  User (string primitivo):   ${formatearMB(bytesRefactor)}`);
  console.log(`  El refactor usa aprox. ${(bytesOriginal / bytesRefactor).toFixed(1)} veces menos memoria.`);
}

if (require.main === module) {
  main();
}

module.exports = { UserOriginal, User, medirMemoria };
