# TP Uso de Memoria en Objetos e Instancias

Análisis de cómo se crean los objetos en memoria en JavaScript, la
diferencia entre instancias y valores primitivos, y buenas prácticas para
no usar memoria de más. Cada parte de la consigna tiene su propio script
en `src/`.

## Estructura del proyecto

```
TP-UsoMemoria/
├── package.json                    # Atajos para correr cada parte (sin dependencias)
├── src/
│   ├── parte2_malas_practicas.js   # Código original + versión corregida
│   ├── parte3_refactor_user.js     # User original vs refactorizado + medición de memoria
│   ├── parte4_instancias.js        # dog1 vs dog2, métodos en el prototipo, fábrica con caché
│   └── parte5_config_singleton.js  # Config (Singleton)
└── tests/                          # Tests unitarios (node:test)
```

## Requisitos

Node.js 18 o superior. No usa librerías externas (no hace falta `npm install`).

## Cómo ejecutar

Desde `TP-UsoMemoria/`:

| Parte   | Comando                                          | Atajo              |
| ------- | ------------------------------------------------ | ------------------ |
| Parte 2 | `node src/parte2_malas_practicas.js`           | `npm run parte2` |
| Parte 3 | `node --expose-gc src/parte3_refactor_user.js` | `npm run parte3` |
| Parte 4 | `node --expose-gc src/parte4_instancias.js`    | `npm run parte4` |
| Parte 5 | `node src/parte5_config_singleton.js`          | `npm run parte5` |
| Tests   | `node --test`                                  | `npm test`       |

`--expose-gc` permite limpiar la memoria antes de medir, para que la
medición sea más precisa. Sin esa opción también funciona.


---

## Parte 1 – Análisis

### ¿Qué pasa en memoria cuando hago `new Dog('Rex')`?

1. Se reserva un **objeto nuevo y vacío en el heap**.
2. Ese objeto se enlaza con `Dog.prototype`, que es donde están guardados
   los métodos de la clase (por ejemplo `ladrar()`), para poder usarlos sin
   copiarlos.
3. Se ejecuta el constructor con `this` apuntando al objeto nuevo, y se le
   guarda `this.name = 'Rex'`.
4. `new` devuelve una **referencia** a ese objeto (algo así como su
   dirección). Si hago `const dog1 = new Dog('Rex')`, la variable `dog1`
   no contiene al perro: contiene la referencia que apunta a él.

### ¿Por qué `dog1` y `dog2` ocupan espacios distintos en memoria?

Porque cada `new` crea un objeto nuevo en el heap, aunque se le pasen los
mismos datos. `dog1` y `dog2` son dos perros distintos que se llaman igual:
cada uno tiene su propio lugar en memoria, y por eso `dog1 === dog2` da
`false` (`===` entre objetos compara si son el **mismo** objeto, no si
tienen el mismo contenido). En cambio, `const dog3 = dog1` no crea otro
perro: copia la referencia, y `dog1` y `dog3` apuntan al mismo objeto.

### ¿Qué diferencia hay entre `"fede"` y `new String("fede")`?

```js
const nombre = "fede";               // valor primitivo
const nombre2 = new String("fede");  // objeto que "envuelve" al texto
```

|                | `"fede"`                        | `new String("fede")`                                     |
| -------------- | --------------------------------- | ---------------------------------------------------------- |
| Qué es        | Un valor primitivo                | Un objeto (wrapper)                                        |
| `typeof`     | `"string"`                      | `"object"`                                               |
| Memoria        | Solo el valor                     | Un objeto entero en el heap, además del texto             |
| `=== "fede"` | `true`                          | `false`                                                  |
| Dos iguales    | `"fede" === "fede"` → `true` | `new String("fede") === new String("fede")` → `false` |

Los dos permiten usar métodos como `.toUpperCase()`: con el primitivo,
JavaScript crea un objeto temporal solo mientras dura esa llamada. Por
eso no hace falta crear el `String` a mano: con `new String` se gasta
memoria y se rompen las comparaciones sin ganar nada.

### Esquema: Stack vs Heap

- **Stack**: donde viven las **variables** de la función que se está
  ejecutando. Es chico y rápido, y se libera solo cuando la función
  termina. Guarda valores primitivos chicos y **referencias** (flechas)
  a los objetos.
- **Heap**: donde viven los **objetos** y las **instancias** de clases.
  Es más grande; los objetos quedan ahí mientras alguna variable los
  apunte, y cuando ya nadie los apunta el recolector de basura (garbage
  collector) los libera.

```js
const edad = 30;
const nombre = "fede";
const nombre2 = new String("fede");
const config = { url: "http://localhost", port: 3000 };
const dog1 = new Dog("Rex");
const dog2 = new Dog("Rex");
const dog3 = dog1;
```

```mermaid
flowchart LR
    subgraph STACK["STACK (variables)"]
        direction TB
        edad["edad = 30"]
        nombre["nombre = 'fede'"]
        nombre2["nombre2 = ref"]
        config["config = ref"]
        dog1["dog1 = ref"]
        dog2["dog2 = ref"]
        dog3["dog3 = ref"]
    end

    subgraph HEAP["HEAP (objetos e instancias)"]
        direction TB
        strObj["Objeto String<br/>'fede'"]
        cfgObj["Objeto literal<br/>{ url, port }"]
        rex1["Instancia de Dog #1<br/>name: 'Rex'"]
        rex2["Instancia de Dog #2<br/>name: 'Rex'"]
        proto["Dog.prototype<br/>ladrar()"]
    end

    nombre2 --> strObj
    config --> cfgObj
    dog1 --> rex1
    dog3 --> rex1
    dog2 --> rex2
    rex1 -.-> proto
    rex2 -.-> proto
```

- **Variables** (`edad`, `nombre`, `dog1`, ...): en el stack. Las que
  tienen un primitivo guardan el valor directamente; las que tienen un
  objeto guardan solo una flecha hacia el heap.
- **Objetos** (`{ url, port }`, el `String` creado con `new`): en el heap.
- **Instancias** (los objetos creados con `new Dog(...)`): también en el
  heap. Son dos instancias distintas aunque tengan el mismo nombre, y las
  dos comparten un único `Dog.prototype` con el método `ladrar()`.
- `dog1` y `dog3` son dos variables pero **una sola instancia**.

> Es un modelo simplificado, que es el que se usa para explicar el tema. Por
> dentro, el motor de JavaScript (V8 en Node y Chrome) hace optimizaciones:
> por ejemplo, los strings también se guardan en el heap y los textos
> iguales pueden compartirse. Pero la idea de "variable → referencia →
> objeto en el heap" es la que explica el comportamiento del código.

---

## Parte 2 – Malas prácticas detectadas

```js
const nombre = new String("Juan");
const apellido = new String("Perez");
const nombreCompleto = nombre + apellido;
const edad = new Number(30);
const activo = new Boolean(true);
```

1. **`new String`, `new Number` y `new Boolean`**: crean un objeto en el
   heap por cada valor, cuando alcanza con el primitivo (`"Juan"`, `30`,
   `true`).
2. **`nombre + apellido`**: para concatenar, JavaScript convierte cada
   objeto de vuelta a primitivo. Los objetos se crearon solo para ser
   desarmados.
3. **Falta el espacio**: el resultado es `"JuanPerez"` (error lógico).
4. **Comparaciones rotas**: `new String("Juan") === "Juan"` da `false` y
   `typeof` devuelve `"object"`.
5. **Booleanos engañosos**: todo objeto es "verdadero", así que
   `if (new Boolean(false))` **entra** al if.

Versión corregida:

```js
const nombre = "Juan";
const apellido = "Perez";
const nombreCompleto = `${nombre} ${apellido}`;
const edad = 30;
const activo = true;
```

## Parte 3 – Refactor de `User`

```js
// Antes
class User {
  constructor(name) {
    this.name = new String(name);
  }
}

// Después
class User {
  constructor(name) {
    this.name = name;
  }
}
```

Antes, cada usuario eran **dos objetos** en el heap (el `User` y el
`String` del nombre); ahora es uno solo. Además, los nombres de `user1` y
`user2` ahora se pueden comparar: `user1.name === user2.name` da `true`.

Medición del script con 1.000.000 de usuarios (los números dependen de la
máquina y de la versión de Node, la proporción se mantiene):

| Versión                         | Memoria  |
| -------------------------------- | -------- |
| `this.name = new String(name)` | ~68.7 MB |
| `this.name = name`             | ~38.2 MB |

`user1` y `user2` siguen siendo dos instancias distintas (cada usuario es
un objeto propio, y está bien que así sea): lo que se eliminó es el objeto
de más que había dentro de cada uno.

## Parte 4 – Instancias y duplicación

```js
const dog1 = new Dog("Rex");
const dog2 = new Dog("Rex");
```

- `dog1 === dog2` es `false`: son dos instancias con los mismos datos, y
  ocupan el doble de memoria que una.
- **Buena práctica: declarar los métodos en la clase.** Así se guardan una
  sola vez en `Dog.prototype` y todas las instancias los comparten. Si se
  crean dentro del constructor (`this.ladrar = function () {...}`), cada
  instancia tiene su propia copia de la función.
  | Dónde está `ladrar()` | `dog1.ladrar === dog2.ladrar` | Memoria con 1.000.000 de perros |
  | ------------------------- | ------------------------------- | ------------------------------- |
  | En el constructor         | `false`                       | ~106.8 MB                       |
  | En la clase (prototipo)   | `true`                        | ~38.2 MB                        |
- **Reutilizar instancias:** si en el programa "Rex" es siempre el mismo
  perro, no hace falta crearlo dos veces. `DogFactory` guarda los perros
  creados en un `Map` y, si se pide uno que ya existe, devuelve el mismo
  objeto. Ojo: solo conviene cuando de verdad es la misma entidad o el
  objeto no se modifica, porque al compartir la instancia, un cambio
  hecho desde una variable se ve desde todas las demás.

## Parte 5 – Desafío: `Config` (Singleton)

`Config` guarda `url` y `port` y solo puede existir una instancia:

```js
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
}
```

- La única instancia se guarda en un campo **estático y privado**
  (`static #instancia`): pertenece a la clase y no se puede tocar desde
  afuera.
- Si ya existe, el constructor hace `return` de esa instancia. En
  JavaScript, cuando un constructor devuelve un objeto, `new` devuelve ese
  objeto: por eso hasta `new Config() === new Config()` da `true`.
- `Servidor`, `ApiClient` y `Logger` usan la configuración. Si se cambia el
  puerto desde un solo lugar, los tres ven el cambio, porque todos tienen
  una referencia al mismo objeto.

Relación con el uso de memoria: sin Singleton, cada parte del programa
podría crear su propia `Config`, con N copias iguales en el heap que además
podrían quedar desincronizadas. Con Singleton hay un solo objeto y todos lo
comparten.
