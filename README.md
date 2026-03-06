
# Graph Search Algorithms Project

## Algoritmos de Búsqueda en Grafos

En este repositorio implementa algunos de los algoritmos fundamentales de búsqueda utilizados en **Inteligencia Artificial** para explorar espacios de estados representados como grafos.

---

# Algoritmos incluidos

El proyecto contiene implementaciones de los siguientes algoritmos:

- **BFS (Breadth First Search)** – Búsqueda en anchura  
- **DFS (Depth First Search)** – Búsqueda en profundidad  
- **UCS (Uniform Cost Search)** – Búsqueda de costo uniforme  
- **A\*** – Búsqueda heurística basada en costo y heurística

Estos algoritmos permiten resolver problemas clásicos como:

- búsqueda de rutas
- resolución de laberintos
- exploración de grafos
- planificación de caminos

---

# Estructura del proyecto

El proyecto contiene los siguientes archivos:

```
graph_search_project/
│
├── graph_search.py
├── example_graph.py
├── example_maze.py
└── README.md
```

### Descripción de los archivos

**graph_search.py**

Implementación de los algoritmos de búsqueda:

- Graph Search
- Breadth First Search (BFS)
- Depth First Search (DFS)
- Uniform Cost Search (UCS)
- A* Search

---

**example_graph.py**

Ejemplo de aplicación de los algoritmos sobre un **grafo con aristas ponderadas**.

Permite comparar el comportamiento de:

- BFS
- DFS
- UCS

---

**example_maze.py**

Ejemplo de resolución de un **laberinto en una rejilla (grid)** utilizando:

- BFS
- A* Search

---

# Cómo ejecutar el proyecto

Asegúrate de tener instalado **Python 3.8 o superior**.

### 1 Ejecutar el ejemplo del grafo

```bash
python example_graph.py
```

Este programa ejecuta los algoritmos de búsqueda sobre un grafo simple y muestra:

- el camino encontrado
- el costo total
- los nodos explorados

---

### 2 Ejecutar el ejemplo del laberinto

```bash
python example_maze.py
```

Este ejemplo utiliza una representación de **laberinto en rejilla**, donde:

```
.  -> celda libre
#  -> obstáculo
```

El algoritmo encuentra un camino desde el **estado inicial** hasta el **estado objetivo**.

---

# Modo de traza (Trace Mode)

Los ejemplos utilizan el parámetro:

```python
trace=True
```

Esto permite imprimir en pantalla:

- el nodo que se está expandiendo
- los nodos agregados a la frontera
- la evolución del algoritmo paso a paso

Esto es especialmente útil para:

- entender el funcionamiento de los algoritmos
- enseñar los conceptos en cursos de **Inteligencia Artificial**
- depurar implementaciones

---

# Aplicaciones de estos algoritmos

Los algoritmos de búsqueda en grafos se utilizan ampliamente en:

- sistemas de navegación GPS
- redes de computadores
- motores de búsqueda web
- videojuegos
- robótica
- planificación automática

---

# Autor

Introducción a la Inteliencia Artificial.  **Algoritmos de Búsqueda en Inteligencia Artificial**.

