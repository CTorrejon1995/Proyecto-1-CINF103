import pygame
import sys

from Frontend.Configuracion import BLANCO
from Frontend.Dibujo import dibujarLaberinto
from Frontend.Panel import dibujarPanel

def animarExploracion(
    pantalla,
    resultado,
    algoritmo,
    laberinto,
    fuente,
    fuente_grande,
    fuente_pequena,
    ancho_laberinto,
    alto_ventana
):
    explorados = set()
    orden = resultado["orden_exploracion"]

    for nodo in orden:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        explorados.add(nodo)
        pantalla.fill(BLANCO)

        dibujarLaberinto(
            pantalla,
            laberinto,
            fuente,
            explorados=explorados
        )

        dibujarPanel(
            pantalla,
            fuente,
            fuente_grande,
            fuente_pequena,
            ancho_laberinto,
            alto_ventana,
            algoritmo
        )

        pygame.display.flip()
        pygame.time.delay(70)

def animarCamino(
    pantalla,
    resultado,
    algoritmo,
    laberinto,
    fuente,
    fuente_grande,
    fuente_pequena,
    ancho_laberinto,
    alto_ventana
):
    explorados = set(
        resultado["orden_exploracion"]
    )

    camino_actual = []

    for nodo in resultado["camino"]:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        camino_actual.append(nodo)
        pantalla.fill(BLANCO)

        dibujarLaberinto(
            pantalla,
            laberinto,
            fuente,
            explorados=explorados,
            camino=camino_actual,
            jugador=nodo
        )

        dibujarPanel(
            pantalla,
            fuente,
            fuente_grande,
            fuente_pequena,
            ancho_laberinto,
            alto_ventana,
            algoritmo
        )

        pygame.display.flip()
        pygame.time.delay(120)