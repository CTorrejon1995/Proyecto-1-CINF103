import pygame
import sys

from Frontend.Configuracion import (
    FPS,
    BLANCO,
    ANCHO_PANEL,
    inicializarVentana
)

from Frontend.Dibujo import (
    dibujarLaberinto,
    dibujarBoton
)

from Frontend.Panel import dibujarPanel

from Frontend.Animaciones import (
    animarExploracion,
    animarCamino
)

from Frontend.Controlador import ejecutarAlgoritmo

from Backend.Distribucion import (
    crearGrafo,
    encontrarInicioMeta
)

def interfaz(laberinto):
    (
        pantalla,
        reloj,
        fuente,
        fuente_grande,
        fuente_pequena,
        ancho_laberinto,
        alto_laberinto,
        ancho_ventana,
        alto_ventana
    ) = inicializarVentana(laberinto)

    G = crearGrafo(laberinto)

    inicio, meta = encontrarInicioMeta(
        laberinto
    )

    algoritmo = "BFS"
    resultado = None
    ejecutando = True

    while ejecutando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                ejecutando = False

            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()

                if boton_bfs.collidepoint(x, y):
                    algoritmo = "BFS"
                    resultado = None

                elif boton_dfs.collidepoint(x, y):
                    algoritmo = "DFS"
                    resultado = None

                elif boton_dijkstra.collidepoint(x, y):
                    algoritmo = "Dijkstra"
                    resultado = None

                elif boton_resolver.collidepoint(x, y):
                    resultado = ejecutarAlgoritmo(
                        algoritmo,
                        G,
                        inicio,
                        meta
                    )

                    animarExploracion(
                        pantalla,
                        resultado,
                        algoritmo,
                        laberinto,
                        fuente,
                        fuente_grande,
                        fuente_pequena,
                        ancho_laberinto,
                        alto_ventana
                    )

                    animarCamino(
                        pantalla,
                        resultado,
                        algoritmo,
                        laberinto,
                        fuente,
                        fuente_grande,
                        fuente_pequena,
                        ancho_laberinto,
                        alto_ventana
                    )

        pantalla.fill(BLANCO)

        dibujarLaberinto(
            pantalla,
            laberinto,
            fuente
        )

        dibujarPanel(
            pantalla,
            fuente,
            fuente_grande,
            fuente_pequena,
            ancho_laberinto,
            alto_ventana,
            algoritmo,
            resultado
        )

        y_botones = alto_ventana - 170

        boton_bfs = dibujarBoton(
            pantalla,
            fuente,
            "BFS",
            ancho_laberinto + 20,
            y_botones,
            90,
            45,
            algoritmo == "BFS"
        )

        boton_dfs = dibujarBoton(
            pantalla,
            fuente,
            "DFS",
            ancho_laberinto + 120,
            y_botones,
            90,
            45,
            algoritmo == "DFS"
        )

        boton_dijkstra = dibujarBoton(
            pantalla,
            fuente,
            "Dijkstra",
            ancho_laberinto + 220,
            y_botones,
            120,
            45,
            algoritmo == "Dijkstra"
        )

        boton_resolver = dibujarBoton(
            pantalla,
            fuente,
            "RESOLVER",
            ancho_laberinto + 70,
            y_botones + 60,
            220,
            50
        )

        pygame.display.flip()
        reloj.tick(FPS)

    pygame.quit()
    sys.exit()