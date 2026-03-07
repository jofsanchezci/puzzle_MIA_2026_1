# Heurística Admisible

## 1. ¿Qué es una heurística?

En los algoritmos de búsqueda informada, una **heurística** es una función que estima el costo que falta para llegar al objetivo desde un estado determinado.

Se representa como:

h(n)

donde:

- **n** = estado actual
- **h(n)** = estimación del costo desde el estado n hasta la meta

En algoritmos como **A\*** se usa la función de evaluación:

f(n) = g(n) + h(n)

donde:

- **g(n)** = costo real desde el estado inicial hasta n
- **h(n)** = costo estimado desde n hasta la meta

---

# Algoritmo A#
![Diagra de Flujo](imagenes/a_star_algo.png)

# 2. Definición de heurística admisible

Una **heurística admisible** es aquella que **nunca sobreestima el costo real mínimo para llegar al objetivo**.

Formalmente:

h(n) ≤ h*(n)

donde:

- **h(n)** = valor de la heurística
- **h*(n)** = costo real mínimo desde n hasta la meta

Esto significa que la heurística puede:

✔ subestimar el costo  
✔ ser exactamente igual al costo real  

pero **nunca puede ser mayor que el costo real**.

---

# 3. Intuición

Una heurística admisible es una **estimación optimista**.

Es como decir:

> “Creo que llegar al objetivo cuesta al menos esto, pero podría costar más.”

Nunca afirma que el camino sea más barato de lo que realmente es.

---

# 4. Ejemplo simple

Supongamos el siguiente grafo:

A ---2--- B ---2--- C ---2--- D

Queremos ir de **A a D**.

Costo real:

A → B → C → D = 6

Si usamos la heurística:

| Nodo | h(n) |
|-----|------|
| A | 5 |
| B | 3 |
| C | 1 |
| D | 0 |

Esta heurística es **admisible** porque nunca supera el costo real.

Ejemplo:

5 ≤ 6  
3 ≤ 4  
1 ≤ 2  
0 ≤ 0  

---

# 5. Ejemplo de heurística NO admisible

Si se usa:

| Nodo | h(n) |
|-----|------|
| A | 10 |

Entonces:

10 > 6

Esto **sobreestima el costo real**, por lo tanto **no es admisible**.

---

# 6. Importancia de la heurística admisible

Si la heurística es admisible:

✔ El algoritmo **A\*** garantiza encontrar el **camino óptimo**.

Si la heurística **no es admisible**, A\* podría encontrar una solución **no óptima**.

---

# 7. Ejemplo en el 8‑Puzzle

En el problema del **8‑Puzzle**, existen heurísticas conocidas que son admisibles.

## 1. Fichas fuera de lugar

h(n) = número de fichas que no están en su posición correcta.

Ejemplo:

1 2 3  
4 5 6  
7 0 8  

Solo la ficha **8** está fuera de lugar.

h(n) = 1

Esta heurística es admisible porque **al menos un movimiento es necesario**.

---

## 2. Distancia Manhattan

h(n) = suma de las distancias Manhattan de cada ficha.

Fórmula:

$h(n) = Σ |x_i - x_i*| + |y_i - y_i*|$

Esta heurística mide cuántos movimientos mínimos necesita cada ficha para llegar a su posición final.

También es **admisible**.

---

# 8. Propiedad importante

Si una heurística es admisible:

$f(n) = g(n) + h(n)$

no subestimará el costo real del camino completo.

Esto permite que **A\*** explore primero los caminos que probablemente llevan a la solución óptima.

---

# 9. Heurística consistente

Existe una propiedad más fuerte llamada **heurística consistente o monótona**.

Se define como:

$h(n) ≤ c(n,n') + h(n')$

donde:

- **c(n,n')** = costo entre los nodos n y n'

Toda heurística consistente es admisible.

---

# 10. Resumen

| Concepto | Significado |
|--------|-------------|
| Heurística | Estimación del costo al objetivo |
| Admisible | Nunca sobreestima el costo real |
| Propósito | Garantizar la optimalidad de A* |
| Ejemplos | Manhattan, fichas fuera de lugar |

---

# Idea fundamental

Una **heurística admisible es una estimación optimista del costo restante**, lo que permite que algoritmos como **A\*** encuentren soluciones óptimas sin explorar todo el espacio de búsqueda.
