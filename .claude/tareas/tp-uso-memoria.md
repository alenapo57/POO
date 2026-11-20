# TP Uso de Memoria en Objetos e Instancias

## Consigna (resumen)
P1 análisis sin código (new Dog('Rex'), dog1 vs dog2, "fede" vs new String("fede")) + esquema Stack vs Heap.
P2 detectar malas prácticas (new String/Number/Boolean, concatenación de wrappers).
P3 refactor de User (this.name = new String(name)).
P4 instancias y duplicación (dog1/dog2 con mismos datos).
P5 desafío: Config Singleton (url, port), todos usan la misma instancia.
Ejemplos en JavaScript. Carpeta TP-UsoMemoria/ existe vacía. Node v24 instalado.

## Decisiones (propuestas, esperando OK)
- JavaScript con Node (la consigna es sobre new String/Number/Boolean de JS; en Python no existe equivalente).
- Sin MVC: el TP es de análisis + scripts cortos por parte. Un archivo por parte en src/.
- Tests con node:test (incluido en Node, sin npm install).
- README con respuestas (borrador para reescribir) + esquema Stack/Heap en Mermaid.
- P4: mostrar dog1 !== dog2, métodos en el prototipo (compartidos) vs funciones creadas en el constructor (duplicadas),
  y fábrica con caché (reutilizar instancias) como opción.
- P3: medición con process.memoryUsage() (primitivos vs wrappers) para que se vea la diferencia.

## Plan
1. Estructura + Parte 2 (código original y corregido) + Parte 3 (refactor + medición).
2. Parte 4 (instancias, prototipo, fábrica con caché).
3. Parte 5 (Config Singleton).
4. Tests node:test.
5. README (Parte 1, esquema, respuestas de cada parte).
6. Verificación final.

## Progreso
- [x] Análisis
- [x] Plan aprobado (JS, sin MVC)
- [x] Paso 1: package.json (scripts, CommonJS, sin dependencias), parte2_malas_practicas.js, parte3_refactor_user.js.
  Medición 1M usuarios: original ~68.7 MB vs refactor ~38.2 MB (~1.8x). Cada archivo exporta funciones y corre demo
  con `require.main === module`.
- [x] Paso 2: parte4_instancias.js (Dog con método en clase, DogMetodoDuplicado, DogFactory con Map). 1M perros:
  constructor ~106.8 MB vs clase ~38.2 MB (~2.8x). Muestra también que dog3 = dog1 copia la referencia.
- [x] Paso 3: parte5_config_singleton.js. `static #instancia` + constructor que hace return de la instancia existente;
  obtenerInstancia(); configurar({url, port}) valida puerto 1-65535; Servidor/ApiClient/Logger la usan. Todo OK.
- [x] Paso 5: README (estructura, comandos, capturas vacía, Parte 1 respuestas + esquema Stack/Heap Mermaid con
  variables/objetos/instancias, Partes 2-5 explicadas con números medidos).
- [x] Paso 6: verificación final OK (4 scripts exit 0, 23 tests). El alumno sacó la sección de capturas y
  reformateó la tabla de comandos. Sin commit.
- [x] Paso 4: tests/parteN.test.js con node:test (23 OK). `npm test` = `node --test` (sin args: con "tests/" fallaba).
