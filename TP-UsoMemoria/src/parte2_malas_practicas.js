/**
 * PARTE 2 - Detectar malas prácticas.
 *
 * versionOriginal() es el código de la consigna, con un comentario en cada
 * mala práctica. versionCorregida() es la misma lógica escrita bien.
 *
 * Se corre con:  node src/parte2_malas_practicas.js
 */

function versionOriginal() {
  // MALA PRÁCTICA 1: new String crea un OBJETO en el heap que "envuelve" al
  // texto. Para guardar un texto alcanza con el valor primitivo "Juan".
  const nombre = new String("Juan");
  const apellido = new String("Perez");

  // MALA PRÁCTICA 2: al usar "+", JavaScript tiene que convertir cada objeto
  // String de vuelta a primitivo (llamando a valueOf). Los objetos no
  // sirvieron para nada: se crearon solo para ser desarmados.
  // ERROR LÓGICO: además falta el espacio -> "JuanPerez".
  const nombreCompleto = nombre + apellido;

  // MALA PRÁCTICA 3: mismo problema con números y booleanos.
  const edad = new Number(30);
  const activo = new Boolean(true);

  return { nombre, apellido, nombreCompleto, edad, activo };
}

function versionCorregida() {
  // Valores primitivos: no se crea ningún objeto extra en el heap.
  const nombre = "Juan";
  const apellido = "Perez";

  // Template string: más legible y con el espacio que faltaba.
  const nombreCompleto = `${nombre} ${apellido}`;

  const edad = 30;
  const activo = true;

  return { nombre, apellido, nombreCompleto, edad, activo };
}

/**
 * Problemas que causan los "wrappers" (new String / Number / Boolean)
 * además de gastar memoria: comparaciones que fallan y booleanos engañosos.
 */
function problemasDeLosWrappers() {
  return {
    // Un objeto nunca es === a un primitivo, aunque "contengan" lo mismo.
    stringIgualAPrimitivo: new String("Juan") === "Juan", // false
    numberIgualAPrimitivo: new Number(30) === 30, // false
    // Dos objetos distintos nunca son iguales entre sí, aunque tengan el mismo texto.
    dosStringsIguales: new String("Juan") === new String("Juan"), // false
    // typeof dice "object", no "string" / "number" / "boolean".
    typeofString: typeof new String("Juan"), // "object"
    // El peor: todo objeto es "truthy", así que new Boolean(false) se comporta como true en un if.
    booleanFalseEsVerdadero: Boolean(new Boolean(false)), // true
  };
}

function main() {
  console.log("=".repeat(65));
  console.log("PARTE 2 - Malas prácticas");
  console.log("=".repeat(65));

  const original = versionOriginal();
  console.log("\n> Versión original:");
  console.log(`  typeof nombre: ${typeof original.nombre}`);
  console.log(`  typeof edad:   ${typeof original.edad}`);
  console.log(`  typeof activo: ${typeof original.activo}`);
  console.log(`  nombreCompleto: "${original.nombreCompleto}"`);

  const corregida = versionCorregida();
  console.log("\n> Versión corregida:");
  console.log(`  typeof nombre: ${typeof corregida.nombre}`);
  console.log(`  typeof edad:   ${typeof corregida.edad}`);
  console.log(`  typeof activo: ${typeof corregida.activo}`);
  console.log(`  nombreCompleto: "${corregida.nombreCompleto}"`);

  const p = problemasDeLosWrappers();
  console.log("\n> Problemas de usar new String / Number / Boolean:");
  const filas = [
    ['new String("Juan") === "Juan"', p.stringIgualAPrimitivo],
    ["new Number(30) === 30", p.numberIgualAPrimitivo],
    ['new String("Juan") === new String("Juan")', p.dosStringsIguales],
    ['typeof new String("Juan")', p.typeofString],
    ["if (new Boolean(false)) ¿entra?", p.booleanFalseEsVerdadero],
  ];
  for (const [expresion, resultado] of filas) {
    console.log(`  ${expresion.padEnd(42)} -> ${resultado}`);
  }
}

if (require.main === module) {
  main();
}

module.exports = { versionOriginal, versionCorregida, problemasDeLosWrappers };
