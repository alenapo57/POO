# TP: Métodos heredados de `object`

Implementación de una clase `Persona` para comprobar el comportamiento de los
métodos que toda clase en Python hereda de `object` (`__str__`, `__repr__`,
`__eq__`, `__hash__`), junto con `type()` y `dir()`, y cómo cambia ese
comportamiento al sobrescribirlos.

---

## Parte 1: Clase básica (sin sobrescribir nada)

### Código

```python
class Persona:
    def __init__(self, nombre, edad, email):
        self.nombre = nombre
        self.edad = edad
        self.email = email


p1 = Persona("Ana", 25, "ana@mail.com")
p2 = Persona("Ana", 25, "ana@mail.com")

print(p1)
print(str(p1))
print(repr(p1))
print(p1 == p2)
print(hash(p1))
print(type(p1))
print(dir(p1))
```

### Salida obtenida

```
<__main__.Persona object at 0x7fa3968e3710>
<__main__.Persona object at 0x7fa3968e3710>
<__main__.Persona object at 0x7fa3968e3710>
False
8771286393713
<class '__main__.Persona'>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__',
 '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__',
 '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__',
 '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__',
 '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__',
 '__weakref__', 'edad', 'email', 'nombre']
```

> La dirección de memoria (`0x7fa3968e3710`) y el valor de `hash(p1)` van a
> variar en cada ejecución; lo importante es la **forma** de la salida, no el
> número exacto.

### Observaciones

- `print(p1)`, `str(p1)` y `repr(p1)` dan exactamente lo mismo: la
  representación por defecto heredada de `object`, con el módulo, el nombre
  de clase y la dirección de memoria.
- `p1 == p2` da `False` aunque ambos objetos tengan los mismos datos.
- `dir(p1)` muestra todos los métodos "dunder" heredados de `object`
  (`__eq__`, `__hash__`, `__str__`, `__repr__`, etc.) más los atributos
  propios de la instancia (`nombre`, `edad`, `email`).

---

## Parte 2: Sobrescribiendo métodos

### Código

```python
class Persona:
    def __init__(self, nombre, edad, email):
        self.nombre = nombre
        self.edad = edad
        self.email = email

    def __str__(self):
        return f"{self.nombre} ({self.edad} años) - {self.email}"

    def __repr__(self):
        return f"Persona(nombre={self.nombre!r}, edad={self.edad!r}, email={self.email!r})"

    def __eq__(self, other):
        if not isinstance(other, Persona):
            return NotImplemented
        return (self.nombre, self.edad, self.email) == (other.nombre, other.edad, other.email)

    def __hash__(self):
        return hash((self.nombre, self.edad, self.email))


p1 = Persona("Ana", 25, "ana@mail.com")
p2 = Persona("Ana", 25, "ana@mail.com")

print(p1)
print(str(p1))
print(repr(p1))
print(p1 == p2)
print(hash(p1) == hash(p2))
print(type(p1))
print(dir(p1))
```

### Salida obtenida

```
Ana (25 años) - ana@mail.com
Ana (25 años) - ana@mail.com
Persona(nombre='Ana', edad=25, email='ana@mail.com')
True
True
<class '__main__.Persona'>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__',
 '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__',
 '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__',
 '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__',
 '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__',
 '__weakref__', 'edad', 'email', 'nombre']
```

### Observaciones

- `print(p1)` y `str(p1)` ahora muestran una representación legible
  pensada para el usuario final.
- `repr(p1)` muestra una representación técnica, pensada para debug, que
  además permitiría reconstruir el objeto (`Persona(nombre='Ana', edad=25, email='ana@mail.com')`).
- `p1 == p2` ahora da `True`, porque la comparación se hace por contenido
  y no por identidad de memoria.
- `hash(p1) == hash(p2)` también da `True`: dos objetos iguales tienen el
  mismo hash, como exige el contrato de Python.
- `dir(p1)` muestra la **misma lista de nombres** que antes (`__eq__`,
  `__hash__`, `__str__`, `__repr__`...), porque `dir()` lista los nombres
  de los métodos disponibles, no de dónde vienen. La diferencia está en
  *qué código* se ejecuta detrás de cada uno: ahora es el tuyo, no el de
  `object`.

---

## Preguntas

### ¿Qué imprime el objeto antes de sobrescribir `__str__()`?

Imprime la representación por defecto heredada de `object`, con el formato
`<módulo.Clase object at dirección_de_memoria>` — por ejemplo:
`<__main__.Persona object at 0x7fa3968e3710>`. No dice nada sobre el
contenido de la persona (nombre, edad, email), solo identifica de qué
clase es y dónde vive en memoria.

### ¿Qué cambia después de implementar `__str__()`?

Python deja de usar el `__str__` genérico de `object` y usa el que definí.
Como `print()` llama internamente a `str(objeto)`, ahora se imprime una
representación legible y útil: `"Ana (25 años) - ana@mail.com"`, en lugar
de la dirección de memoria.

### ¿Por qué `p1 == p2` primero da `False`?

Porque el `__eq__` heredado de `object` compara **identidad**, no
contenido — es equivalente a `p1 is p2`. Aunque `p1` y `p2` tengan
exactamente los mismos atributos, son dos objetos distintos en memoria,
así que la igualdad por defecto da `False`.

### ¿Por qué después puede dar `True`?

Porque al sobrescribir `__eq__` cambia el criterio de comparación: ya no
se compara la dirección de memoria, sino los valores de los atributos
(`nombre`, `edad`, `email`). Como `p1` y `p2` tienen los mismos valores,
la nueva lógica devuelve `True`.

### ¿Qué relación tienen `__eq__()` y `__hash__()`?

Deben ser **consistentes** entre sí: si dos objetos son iguales según
`__eq__` (`a == b` es `True`), entonces **deben** tener el mismo hash
(`hash(a) == hash(b)`). Esto es necesario porque estructuras como `set` y
`dict` usan el hash para ubicar objetos en "buckets" internos y después
usan `__eq__` para desambiguar dentro del mismo bucket. Si dos objetos
iguales tuvieran hashes distintos, podrían terminar duplicados en un
`set` o no encontrarse como clave en un `dict` aunque "sean iguales".

Por eso, en Python, **si sobrescribís `__eq__` sin tocar `__hash__`,
Python pone `__hash__` en `None` automáticamente** (el objeto deja de ser
hasheable). Para que vuelva a ser hasheable hay que definir `__hash__`
explícitamente, basado en los mismos atributos que usa `__eq__` — que es
justo lo que se hizo en la Parte 2.

### ¿Cuál sería el equivalente de `getClass()` de Java en Python?

El equivalente directo es `type(objeto)`, que devuelve la clase del
objeto (igual que `getClass()` en Java). También se puede usar
`objeto.__class__`, que es lo mismo pero accedido como atributo en vez de
como función.

```python
type(p1)              # <class '__main__.Persona'>
p1.__class__           # <class '__main__.Persona'>
type(p1) == type(p2)   # True, mismo tipo
```

Una diferencia con Java: en Python `type()` también sirve para crear
clases dinámicamente (es la metaclase base de todo el sistema de tipos),
pero para el uso típico de "decime de qué clase es este objeto",
`type(obj)` es el análogo directo de `obj.getClass()`.
