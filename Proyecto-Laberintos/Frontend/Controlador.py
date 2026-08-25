from Backend.Algoritmos import *

from Backend.Datos import (
    reconstruirCamino,
    calcularCosto
)

def ejecutarAlgoritmo(algoritmo, grafo, inicio, meta):
    if algoritmo == "BFS":
        anteriores, explorados, orden = bfs(
            grafo,
            inicio,
            meta
        )

    elif algoritmo == "DFS":
        anteriores, explorados, orden = dfs(
            grafo,
            inicio,
            meta
        )

    else:
        distancias, anteriores, explorados, orden = dijkstra(
            grafo,
            inicio,
            meta
        )

    camino = reconstruirCamino(
        anteriores,
        inicio,
        meta
    )

    costo = (
        calcularCosto(grafo, camino)
        if camino
        else 0
    )

    resultado = {
        "algoritmo": algoritmo,
        "nodos_explorados": len(explorados),
        "movimientos": len(camino) - 1 if camino else 0,
        "costo": costo,
        "camino": camino,
        "orden_exploracion": orden
    }

    return resultado