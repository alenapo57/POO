const { test } = require("node:test");
const assert = require("node:assert/strict");

const { UserOriginal, User, medirMemoria } = require("../src/parte3_refactor_user.js");

test("UserOriginal guarda el nombre como objeto String", () => {
  const user = new UserOriginal("Ana");
  assert.equal(typeof user.name, "object");
  assert.ok(user.name instanceof String);
});

test("User refactorizado guarda el nombre como string primitivo", () => {
  assert.equal(typeof new User("Ana").name, "string");
});

test("con el refactor, dos usuarios con el mismo nombre tienen nombres iguales (===)", () => {
  assert.equal(new UserOriginal("Ana").name === new UserOriginal("Ana").name, false);
  assert.equal(new User("Ana").name === new User("Ana").name, true);
});

test("los usuarios siguen siendo instancias distintas aunque tengan el mismo nombre", () => {
  assert.notEqual(new User("Ana"), new User("Ana"));
});

test("el refactor usa menos memoria que la versión original", () => {
  const cantidad = 200_000;
  assert.ok(medirMemoria(UserOriginal, cantidad) > medirMemoria(User, cantidad));
});
