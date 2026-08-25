# 🧩 Resolución de Laberintos mediante Algoritmos de Búsqueda

Proyecto desarrollado en **Python** para estudiar y visualizar el comportamiento de distintos algoritmos de búsqueda aplicados a la resolución de laberintos.

El programa representa el laberinto como un **grafo ponderado** y permite comparar visualmente tres algoritmos clásicos:

* **BFS (Breadth-First Search)**
* **DFS (Depth-First Search)**
* **Dijkstra**

Además de encontrar un camino entre un punto de inicio y una meta, el programa permite visualizar el proceso de exploración de los nodos y analizar métricas como el número de nodos explorados, cantidad de movimientos y costo total del recorrido.

---

## 🎯 Objetivo

El objetivo principal del proyecto es **comparar el comportamiento de diferentes algoritmos de búsqueda sobre una misma estructura de laberinto**, considerando tanto la forma en que exploran el espacio como la calidad del camino encontrado.

A diferencia de un laberinto tradicional donde todos los movimientos tienen el mismo costo, este proyecto incorpora **casillas con diferentes pesos**, permitiendo observar una diferencia importante entre los algoritmos no ponderados y Dijkstra.

---

## 🧠 Algoritmos implementados

### BFS — Breadth-First Search

BFS explora el grafo por niveles, visitando primero los nodos que se encuentran a menor cantidad de movimientos desde el origen.

En este proyecto resulta útil para encontrar caminos con el **menor número de movimientos** cuando todas las aristas tienen el mismo costo.

**Complejidad temporal:** `O(V + E)`

---

### DFS — Depth-First Search

DFS explora el grafo profundizando en una dirección antes de retroceder y continuar por otras alternativas.

No garantiza encontrar el camino de menor costo ni el camino con menor cantidad de movimientos, pero permite visualizar una estrategia de exploración completamente diferente a BFS.

**Complejidad temporal:** `O(V + E)`

---

### Dijkstra

Dijkstra considera los pesos asociados a las aristas del grafo y selecciona progresivamente los caminos de menor costo acumulado.

En este proyecto es especialmente importante debido a la existencia de diferentes tipos de casillas con distintos costos.

**Complejidad temporal:** `O((V + E) log V)` utilizando una cola de prioridad.

---

## 🗺️ Representación del laberinto

El laberinto se representa mediante una matriz donde cada posición corresponde a una casilla.

| Elemento  | Representación | Descripción             |
| --------- | -------------: | ----------------------- |
| 🧱 Muro   |            `1` | Casilla no transitable  |
| ⬜ Camino  |            `0` | Casilla transitable     |
| 🟢 Inicio |            `S` | Punto de partida        |
| 🔴 Meta   |            `M` | Punto de llegada        |
| 🔵 P      |            `P` | Casilla con costo `0.5` |
| 🟠 C1     |           `C1` | Casilla con costo `3`   |
| 🟣 C2     |           `C2` | Casilla con costo `5`   |

Los costos utilizados son:

```text
P  → 0.5
C1 → 3
C2 → 5
0  → 1
```

Los muros (`1`) no forman parte del grafo.

---

## ⚙️ Funcionamiento

El flujo general del programa es:

```text
Matriz del laberinto
        │
        ▼
Construcción del grafo
        │
        ▼
Identificación de Inicio y Meta
        │
        ▼
Selección del algoritmo
        │
        ├── BFS
        ├── DFS
        └── Dijkstra
        │
        ▼
Exploración del grafo
        │
        ▼
Reconstrucción del camino
        │
        ▼
Cálculo de métricas
        │
        ▼
Visualización animada
```

Cada algoritmo registra el **orden en que explora los nodos**, permitiendo reproducir visualmente su comportamiento.

---

## 🖥️ Interfaz gráfica

La aplicación utiliza **Pygame** para mostrar el laberinto y controlar la ejecución.

La interfaz permite:

1. Seleccionar **BFS**.
2. Seleccionar **DFS**.
3. Seleccionar **Dijkstra**.
4. Ejecutar el algoritmo seleccionado.
5. Observar la exploración de los nodos.
6. Observar la construcción progresiva del camino encontrado.
7. Consultar las métricas obtenidas.

Durante la ejecución se muestran:

* Algoritmo utilizado.
* Nodos explorados.
* Número de movimientos.
* Costo total.
* Camino encontrado.

---

## 📊 Métricas

Para cada algoritmo se registran tres métricas principales:

### Nodos explorados

Cantidad de nodos visitados durante la búsqueda.

Permite analizar cuánto espacio del grafo necesitó explorar cada algoritmo.

### Movimientos

Cantidad de desplazamientos necesarios para recorrer el camino encontrado.

### Costo total

Suma de los pesos de las aristas correspondientes al camino encontrado.

Esta métrica es especialmente relevante para **Dijkstra**, ya que su objetivo es minimizar el costo acumulado y no necesariamente la cantidad de movimientos.

---

## 📁 Estructura del proyecto

```text
Código/
│
├── main.py
│
├── Backend/
│   ├── Algoritmos.py
│   ├── Datos.py
│   ├── Distribucion.py
│   ├── Resultados.py
│   └── Visualizaciones.py
│
└── Frontend/
    ├── Animaciones.py
    ├── Configuracion.py
    ├── Controlador.py
    ├── Dibujo.py
    ├── Interfaz.py
    └── Panel.py
```

### Backend

Contiene la lógica principal del proyecto.

* `Algoritmos.py`
  Implementación de BFS, DFS y Dijkstra.

* `Datos.py`
  Reconstrucción del camino y cálculo de costos.

* `Distribucion.py`
  Conversión del laberinto a un grafo utilizando `NetworkX` y asignación de pesos.

* `Resultados.py`
  Ejecución de los algoritmos y generación de resultados.

* `Visualizaciones.py`
  Visualización del grafo y resultados mediante `Matplotlib`.

### Frontend

Contiene la interfaz gráfica y las animaciones.

* `Animaciones.py`
  Animaciones de exploración y recorrido del camino.

* `Configuracion.py`
  Configuración de dimensiones, FPS y colores.

* `Controlador.py`
  Conecta la interfaz con los algoritmos.

* `Dibujo.py`
  Renderizado del laberinto y botones.

* `Interfaz.py`
  Ventana principal e interacción con el usuario.

* `Panel.py`
  Panel lateral con información y métricas.

---

## 🛠️ Tecnologías utilizadas

* **Python 3**
* **NetworkX** — Representación y manipulación de grafos.
* **Pygame** — Interfaz gráfica y animaciones.
* **Matplotlib** — Visualización del grafo.
* `heapq` — Cola de prioridad utilizada por Dijkstra.
* `collections.deque` — Cola utilizada por BFS.

---

## 🚀 Instalación

Se recomienda utilizar un entorno virtual para instalar las dependencias.

### 1. Clonar el repositorio

```bash
git clone https://github.com/USUARIO/NOMBRE-REPOSITORIO.git
cd NOMBRE-REPOSITORIO
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En Windows:

```bash
.venv\Scripts\activate
```

En Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install networkx pygame matplotlib
```

### 5. Ejecutar el programa

```bash
python main.py
```

---

## 🔬 Comparación conceptual

Una de las principales características del proyecto es que permite observar que **"encontrar un camino" y "encontrar el mejor camino" no son necesariamente lo mismo**.

| Algoritmo | Considera pesos | Menor cantidad de movimientos | Menor costo |
| --------- | :-------------: | :---------------------------: | :---------: |
| BFS       |        ❌        |               ✅*              |      ❌      |
| DFS       |        ❌        |               ❌               |      ❌      |
| Dijkstra  |        ✅        |               ❌               |      ✅      |

* BFS encuentra el camino con menor cantidad de aristas cuando el grafo no tiene pesos diferenciados.

Por esta razón, un camino encontrado por BFS puede tener menos movimientos pero ser **más costoso** que otro camino disponible.

Dijkstra, en cambio, puede elegir un camino con más movimientos si este posee un **menor costo acumulado**.

---

## 📚 Conceptos estudiados

Este proyecto permite aplicar de manera práctica conceptos relacionados con:

* Teoría de grafos.
* Búsqueda en grafos.
* BFS.
* DFS.
* Dijkstra.
* Grafos ponderados.
* Colas y pilas.
* Colas de prioridad.
* Reconstrucción de caminos.
* Complejidad algorítmica.
* Visualización de algoritmos.
* Programación modular.
* Interfaces gráficas con Python.

---

## 👨‍💻 Autor

**Christopher Torrejón**

Proyecto académico desarrollado en Python con fines de aprendizaje y experimentación con algoritmos de búsqueda y teoría de grafos.
