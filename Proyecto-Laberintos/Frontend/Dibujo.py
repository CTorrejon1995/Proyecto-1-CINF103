import pygame

from Frontend.Configuracion import (
    ANCHO_CELDA,
    ALTO_CELDA,
    NEGRO,
    BLANCO,
    GRIS,
    GRIS_OSCURO,
    VERDE,
    AZUL,
    NARANJA,
    MORADO,
    EXPLORADO,
    ROJO,
    CAMINO
)

def obtenerColorCasilla(casilla):
    if casilla == 1:
        return GRIS_OSCURO

    elif casilla == "S":
        return VERDE

    elif casilla == "M":
        return ROJO

    elif casilla == "P":
        return AZUL

    elif casilla == "C1":
        return NARANJA

    elif casilla == "C2":
        return MORADO

    else:
        return BLANCO


def dibujarLaberinto(
    pantalla,
    laberinto,
    fuente,
    explorados=None,
    camino=None,
    jugador=None
):
    if explorados is None:
        explorados = set()

    if camino is None:
        camino = []

    for fila in range(len(laberinto)):
        for columna in range(len(laberinto[0])):
            x = columna * ANCHO_CELDA
            y = fila * ALTO_CELDA

            casilla = laberinto[fila][columna]
            color = obtenerColorCasilla(casilla)

            pygame.draw.rect(
                pantalla,
                color,
                (
                    x,
                    y,
                    ANCHO_CELDA,
                    ALTO_CELDA
                )
            )

            nodo = (fila, columna)

            if nodo in explorados:
                pygame.draw.rect(
                    pantalla,
                    EXPLORADO,
                    (
                        x + 5,
                        y + 5,
                        ANCHO_CELDA - 10,
                        ALTO_CELDA - 10
                    )
                )

            if nodo in camino:
                pygame.draw.rect(
                    pantalla,
                    CAMINO,
                    (
                        x + 8,
                        y + 8,
                        ANCHO_CELDA - 16,
                        ALTO_CELDA - 16
                    )
                )

            if jugador == nodo:
                pygame.draw.circle(
                    pantalla,
                    VERDE,
                    (
                        x + ANCHO_CELDA // 2,
                        y + ALTO_CELDA // 2
                    ),
                    15
                )

            pygame.draw.rect(
                pantalla,
                NEGRO,
                (
                    x,
                    y,
                    ANCHO_CELDA,
                    ALTO_CELDA
                ),
                1
            )

            if casilla != 0 and casilla != 1:
                texto = fuente.render(
                    str(casilla),
                    True,
                    NEGRO
                )

                rect_texto = texto.get_rect(
                    center=(
                        x + ANCHO_CELDA // 2,
                        y + ALTO_CELDA // 2
                    )
                )

                pygame.draw.rect(
                    pantalla,
                    BLANCO,
                    rect_texto.inflate(8, 4)
                )

                pantalla.blit(
                    texto,
                    rect_texto
                )

def dibujarBoton(
    pantalla,
    fuente,
    texto,
    x,
    y,
    ancho,
    alto,
    activo=False
):
    color = AZUL if activo else GRIS

    pygame.draw.rect(
        pantalla,
        color,
        (
            x,
            y,
            ancho,
            alto
        ),
        border_radius=8
    )

    texto_render = fuente.render(
        texto,
        True,
        BLANCO
    )

    rect = texto_render.get_rect(
        center=(
            x + ancho // 2,
            y + alto // 2
        )
    )

    pantalla.blit(
        texto_render,
        rect
    )

    return pygame.Rect(
        x,
        y,
        ancho,
        alto
    )