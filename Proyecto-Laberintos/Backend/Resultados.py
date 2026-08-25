from Backend.Distribucion import *
from Backend.Algoritmos import *
from Backend.Datos import *
from Backend.Visualizaciones import *

laberinto = [
    [1,   1,    1,    1,    1,   1,    1,    1,    1,   1],
    [1,  "S",   0,    0,   "C1", 1,    0,   "P",   0,   1],
    [1,   0,    1,    1,    0,   1,   "C1",  1,     0,   1],
    [1,  "P",  0,    1,    0,   0,    0,     1,    "C2", 1],
    [1,   1,    0,    1,    1,   1,   "P",   1,     0,   1],
    [1,   0,    0,   "C2",   0,  "C1",  0,     0,     0,   1],
    [1,   0,    1,    1,    1,   1,    1,      1,    "C1", 1],
    [1,  "P",  0,    0,   "C1", 0,   "P",    0,     0,   1],
    [1,   1,    1,    1,    0,   1,   "C2",    0,    "M",  1],
    [1,   1,    1,    1,    1,   1,    1,      1,     1,   1]
]

G = crearGrafo(laberinto)
inicio, meta = encontrarInicioMeta(laberinto)
algoritmos = [dijkstra, bfs, dfs]
algoritmos_nombres = ["Dijkstra", "BFS", "DFS"]

for i in range(len(algoritmos)):
    if algoritmos_nombres[i] == "Dijkstra":
        distancias, anteriores, explorados, orden = algoritmos[i](G, inicio, meta)
        camino = reconstruirCamino(anteriores, inicio, meta)
        costo = distancias[meta]

    else:
        anteriores, explorados, orden = algoritmos[i](G, inicio, meta)
        camino = reconstruirCamino(anteriores, inicio, meta)
        costo = calcularCosto(G, camino) if camino else 0

    mostrarResultado(
        algoritmos_nombres[i],
        camino,
        explorados,
        costo
    )

graficarGrafo(G)