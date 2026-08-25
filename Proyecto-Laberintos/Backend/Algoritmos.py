import heapq
from collections import deque

def dijkstra(grafo, inicio, meta):
    distancias = {
        nodo: float('inf')
        for nodo in grafo
    }

    anteriores = {
        nodo: None
        for nodo in grafo
    }

    distancias[inicio] = 0
    cola_prioridad = [(0, inicio)]
    explorados = set()
    orden_exploracion = []

    while cola_prioridad:
        distancia_actual, nodo_actual = heapq.heappop(
            cola_prioridad
        )

        if nodo_actual in explorados:
            continue

        explorados.add(nodo_actual)
        orden_exploracion.append(nodo_actual)

        if nodo_actual == meta:
            break

        for vecino, datos in grafo[nodo_actual].items():
            peso_arista = datos["weight"]
            nueva_distancia = (
                distancia_actual + peso_arista
            )

            if nueva_distancia < distancias[vecino]:
                distancias[vecino] = nueva_distancia
                anteriores[vecino] = nodo_actual

                heapq.heappush(
                    cola_prioridad,
                    (nueva_distancia, vecino)
                )

    return distancias, anteriores, explorados, orden_exploracion

def bfs(grafo, inicio, meta):
    anteriores = {
        nodo: None
        for nodo in grafo
    }

    explorados = set()
    orden_exploracion = []
    cola = deque([inicio])

    explorados.add(inicio)

    while cola:
        nodo_actual = cola.popleft()
        orden_exploracion.append(nodo_actual)

        if nodo_actual == meta:
            break

        for vecino in grafo[nodo_actual]:
            if vecino not in explorados:
                explorados.add(vecino)
                anteriores[vecino] = nodo_actual
                cola.append(vecino)

    return anteriores, explorados, orden_exploracion

def dfs(grafo, inicio, meta):
    anteriores = {
        nodo: None
        for nodo in grafo
    }

    explorados = set()
    orden_exploracion = []
    pila = [inicio]

    while pila:
        nodo_actual = pila.pop()

        if nodo_actual in explorados:
            continue

        explorados.add(nodo_actual)
        orden_exploracion.append(nodo_actual)

        if nodo_actual == meta:
            break

        for vecino in grafo[nodo_actual]:
            if vecino not in explorados:
                anteriores[vecino] = nodo_actual
                pila.append(vecino)

    return anteriores, explorados, orden_exploracion