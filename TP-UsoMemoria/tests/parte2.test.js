const { test } = require("node:test");
const assert = require("node:assert/strict");

const {
  versionOriginal,
  versionCorregida,
  problemasDeLosWrappers,
} = require("../src/parte2_malas_practicas.js");

test("la versión original usa objetos (wrappers) en vez de primitivos", () => {
  const { nombre, apellido, edad, activo } = versionOriginal();
  for (const valor of [nombre, apellido, edad, activo]) {
    assert.equal(typeof valor, "object");
  }
});

test("la versión original arma el nombre completo sin espacio", () => {
  assert.equal(versionOriginal().nombreCompleto, "JuanPerez");
});

test("la versión corregida usa primitivos", () => {
  const { nombre, apellido, edad, activo } = versionCorregida();
  assert.equal(typeof nombre, "string");
  assert.equal(typeof apellido, "string");
  assert.equal(typeof edad, "number");
  assert.equal(typeof activo, "boolean");
});

test("la versión corregida arma el nombre completo con espacio", () => {
  assert.equal(versionCorregida().nombreCompleto, "Juan Perez");
});

test("los wrappers rompen las comparaciones y los booleanos", () => {
  const p = problemasDeLosWrappers();
  assert.equal(p.stringIgualAPrimitivo, false);
  assert.equal(p.numberIgualAPrimitivo, false);
  assert.equal(p.dosStringsIguales, false);
  assert.equal(p.typeofString, "object");
  assert.equal(p.booleanFalseEsVerdadero, true);
});
