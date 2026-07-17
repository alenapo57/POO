# TP: Métodos heredados de `object`

Implementación de una clase `Persona` para comprobar el comportamiento de los
métodos que toda clase en Python hereda de `object` (`__str__`, `__repr__`,
`__eq__`, `__hash__`), junto con `type()` y `dir()`, y cómo cambia ese
comportamiento al sobrescribirlos.

## Estructura del proyecto

```
TP-MetodosHeredados/
├── src/
│   ├── __init__.py
│   ├── main.py       # Script de demostracion
│   └── persona.py    # Clase Persona con los metodos sobrescritos
├── tests/
│   ├── __init__.py
│   └── test_persona.py  # Tests unitarios (unittest)
└── README.md
```

## Cómo correr el script de demo

```bash
python -m src.main
```

### Salida real obtenida

```
Ana (25 años) - ana@mail.com
Ana (25 años) - ana@mail.com
Persona(nombre='Ana', edad=25, email='ana@mail.com')
True
True
<class 'src.persona.Persona'>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__',
 '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__',
 '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__',
 '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__',
 '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__',
 '__weakref__', 'edad', 'email', 'nombre']
```

Nota: `type(p1)` muestra `<class 'src.persona.Persona'>` porque `Persona`
dejó de definirse en el script principal y pasó a vivir en `src/persona.py`.

## Cómo correr los tests unitarios

```bash
python -m unittest discover -v tests
```

### Salida real obtenida

```
test_comparacion_con_otro_tipo_no_es_igual ... ok
test_identidad_no_es_requisito_para_igualdad ... ok
test_personas_con_datos_distintos_no_son_iguales ... ok
test_personas_con_mismos_datos_son_iguales ... ok
test_hash_es_consistente_con_eq ... ok
test_persona_como_clave_de_diccionario ... ok
test_persona_es_hasheable_y_usable_en_set ... ok
test_personas_distintas_pueden_tener_hash_distinto ... ok
test_repr_devuelve_formato_reconstructible ... ok
test_repr_permite_reconstruir_el_objeto ... ok
test_print_usa_str ... ok
test_str_devuelve_formato_legible ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.004s

OK
```

## Cobertura de los tests

| Método      | Casos cubiertos                                                                                            |
| ------------ | ---------------------------------------------------------------------------------------------------------- |
| `__str__`  | Formato legible, uso implícito vía`print()`/f-string                                                   |
| `__repr__` | Formato técnico, y que el resultado sea reconstructible con`eval()`                                     |
| `__eq__`   | Igualdad por contenido, desigualdad por datos distintos, comparación con otro tipo, identidad ≠ igualdad |
| `__hash__` | Consistencia hash-eq, uso como elemento de`set`, uso como clave de `dict`                              |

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
justo lo que se hizo en `src/persona.py`.

### ¿Cuál sería el equivalente de `getClass()` de Java en Python?

El equivalente directo es `type(objeto)`, que devuelve la clase del
objeto (igual que `getClass()` en Java). También se puede usar
`objeto.__class__`, que es lo mismo pero accedido como atributo en vez de
como función.

```python
type(p1)              # <class 'src.persona.Persona'>
p1.__class__           # <class 'src.persona.Persona'>
type(p1) == type(p2)   # True, mismo tipo
```

Una diferencia con Java: en Python `type()` también sirve para crear
clases dinámicamente (es la metaclase base de todo el sistema de tipos),
pero para el uso típico de "decime de qué clase es este objeto",
`type(obj)` es el análogo directo de `obj.getClass()`.
