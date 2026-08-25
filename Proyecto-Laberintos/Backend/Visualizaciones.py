import matplotlib.pyplot as plt
import networkx as nx

def graficarGrafo(G):
    pos = {
        (fila, columna): (columna, -fila)
        for fila, columna in G.nodes
    }

    etiquetas = nx.get_node_attributes(G, "tipo")

    nx.draw(
        G,
        pos,
        labels = etiquetas,
        with_labels = True,
        node_size = 700
    )

    pesos = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels = pesos
    )

    plt.show()

def mostrarResultado(algoritmo, camino, explorados, costo):
    print("\n===================================")
    print("Algoritmo:", algoritmo)
    print("Nodos explorados:", len(explorados))

    if not camino:
        print("No existe un camino hasta la meta.")
        print("===================================")
        return

    print("Número de movimientos:", len(camino) - 1)
    print("Costo total:", costo)
    print("Camino:", " → ".join(map(str, camino)))
    print("===================================")