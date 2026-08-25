def reconstruirCamino(anteriores, inicio, meta):
    camino = []
    actual = meta

    while actual is not None:
        camino.append(actual)
        actual = anteriores[actual]

    camino.reverse()

    if camino[0] != inicio:
        return []

    return camino

def calcularCosto(grafo, camino):
    costo = 0

    for i in range(len(camino) - 1):
        nodo_actual = camino[i]
        siguiente = camino[i + 1]
        costo += grafo[nodo_actual][siguiente]["weight"]

    return costo