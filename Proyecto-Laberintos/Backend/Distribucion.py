import networkx as nx

def peso(casilla):
    if casilla == "C1":
        return 3

    elif casilla == "C2":
        return 5

    elif casilla == "P":
        return 0.5

    else:
        return 1

def crearGrafo(laberinto):
    G = nx.Graph()

    for fila in range(len(laberinto)):
        for columna in range(len(laberinto[0])):
            if laberinto[fila][columna] != 1:
                G.add_node(
                    (fila, columna),
                    tipo = laberinto[fila][columna]
                )

                if fila > 0 and laberinto[fila - 1][columna] != 1:
                    G.add_edge(
                        (fila, columna),
                        (fila - 1, columna),
                        weight = peso(laberinto[fila - 1][columna])
                    )

                if columna > 0 and laberinto[fila][columna - 1] != 1:
                    G.add_edge(
                        (fila, columna),
                        (fila, columna - 1),
                        weight=  peso(laberinto[fila][columna - 1])
                    )

    return G

def encontrarInicioMeta(laberinto):
    inicio = None
    meta = None

    for fila in range(len(laberinto)):
        for columna in range(len(laberinto[0])):
            if laberinto[fila][columna] == "S":
                inicio = (fila, columna)

            elif laberinto[fila][columna] == "M":
                meta = (fila, columna)

    return inicio, meta