# Sistema de Gestión de Tienda — POO en Python

## Tema elegido

Se modela el funcionamiento básico de una **tienda de productos**, donde los clientes pueden seleccionar artículos y armarlos en un carrito de compras. El sistema permite registrar productos con su stock, asociar clientes y gestionar sus compras a través de un menú interactivo.

---

## Clases y lo que representa cada una

### `Producto`

Representa un artículo disponible para la venta. Almacena el nombre, el precio y la cantidad en stock. Controla si hay unidades disponibles y descuenta el stock cuando un producto es agregado al carrito.

### `Cliente`

Representa a una persona registrada en la tienda. Cada cliente recibe un ID único generado automáticamente y se identifica por su nombre.

### `Carrito`

Representa la selección de compra de un cliente. Agrupa los productos que el cliente fue eligiendo y calcula el total a pagar. Verifica el stock antes de agregar cada producto.

### `Tienda`

Representa el negocio en sí. Administra el catálogo de productos y la lista de clientes registrados. Es el punto de entrada del sistema: desde ella se buscan productos y clientes para operar.

---

## Relaciones entre las clases

| Relación                   | Tipo         | Descripción                                                                          |
| --------------------------- | ------------ | ------------------------------------------------------------------------------------- |
| `Tienda` → `Producto`  | Composición | La tienda contiene y administra el catálogo de productos                             |
| `Tienda` → `Cliente`   | Composición | La tienda contiene y administra los clientes registrados                              |
| `Carrito` → `Cliente`  | Asociación  | Un carrito le pertenece a un cliente específico                                      |
| `Carrito` → `Producto` | Dependencia  | El carrito necesita productos para funcionar: los agrega y consulta su precio y stock |

---

## Conceptos de POO aplicados

- **Constructores (`__init__`):** cada clase inicializa sus datos al momento de crear el objeto.
- **Encapsulamiento:** todos los atributos son privados (`__atributo`) y se accede a ellos mediante `@property`, evitando modificaciones directas desde afuera.
- **Atributos:** cada clase tiene los suyos propios según su responsabilidad (nombre, precio, stock, lista de items, etc.).
- **Métodos:** cada clase define comportamientos específicos como `hay_stock()`, `descontar_stock()`, `agregar()`, `total()`, `mostrar()`.
- **Organización:** el código está dividido en secciones claras. Primero las clases (cada una con una sola responsabilidad) y luego la función `menu()` que maneja la interacción con el usuario, separada de la lógica de negocio.

---

## Menú interactivo

El programa ofrece las siguientes opciones al ejecutarse:

1. Ver catálogo de productos
2. Ver clientes registrados
3. Seleccionar un cliente (abre su carrito)
4. Agregar un producto al carrito
5. Ver carrito con el total
6. Vaciar el carrito
7. Salir
