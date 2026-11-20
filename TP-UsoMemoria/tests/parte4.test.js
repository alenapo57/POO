const { test } = require("node:test");
const assert = require("node:assert/strict");

const { Dog, DogMetodoDuplicado, DogFactory, medirMemoria } = require("../src/parte4_instancias.js");

test("dos new Dog('Rex') son objetos distintos con el mismo nombre", () => {
  const dog1 = new Dog("Rex");
  const dog2 = new Dog("Rex");
  assert.notEqual(dog1, dog2);
  assert.equal(dog1.name, dog2.name);
});

test("asignar una variable copia la referencia, no el objeto", () => {
  const dog1 = new Dog("Rex");
  const dog3 = dog1;
  dog3.name = "Firulais";
  assert.equal(dog1, dog3);
  assert.equal(dog1.name, "Firulais");
});

test("el método declarado en la clase se comparte por el prototipo", () => {
  const dog1 = new Dog("Rex");
  const dog2 = new Dog("Toby");
  assert.equal(dog1.ladrar, dog2.ladrar);
  assert.equal(Object.hasOwn(dog1, "ladrar"), false);
  assert.equal(dog1.ladrar(), "Rex dice: ¡Guau!");
});

test("el método creado en el constructor se duplica en cada instancia", () => {
  const dog1 = new DogMetodoDuplicado("Rex");
  const dog2 = new DogMetodoDuplicado("Rex");
  assert.notEqual(dog1.ladrar, dog2.ladrar);
  assert.equal(Object.hasOwn(dog1, "ladrar"), true);
});

test("declarar el método en la clase usa menos memoria", () => {
  const cantidad = 200_000;
  assert.ok(medirMemoria(DogMetodoDuplicado, cantidad) > medirMemoria(Dog, cantidad));
});

test("la fábrica devuelve la misma instancia para el mismo nombre", () => {
  const fabrica = new DogFactory();
  assert.equal(fabrica.obtener("Rex"), fabrica.obtener("Rex"));
  assert.notEqual(fabrica.obtener("Rex"), fabrica.obtener("Toby"));
  assert.equal(fabrica.cantidadCreados, 2);
});
