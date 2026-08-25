import pygame

from Frontend.Configuracion import (
    ANCHO_PANEL,
    BLANCO,
    NEGRO,
    CAMINO
)

def dibujarPanel(
    pantalla,
    fuente,
    fuente_grande,
    fuente_pequena,
    ancho_laberinto,
    alto_ventana,
    algoritmo,
    resultado=None
):
    x = ancho_laberinto

    pygame.draw.rect(
        pantalla,
        NEGRO,
        (
            x,
            0,
            ANCHO_PANEL,
            alto_ventana
        )
    )

    titulo = fuente_grande.render(
        "Resolución de Laberintos",
        True,
        BLANCO
    )

    pantalla.blit(
        titulo,
        (
            x + 20,
            25
        )
    )

    texto = fuente.render(
        "Algoritmo:",
        True,
        BLANCO
    )

    pantalla.blit(
        texto,
        (
            x + 20,
            80
        )
    )

    algoritmo_texto = fuente.render(
        algoritmo,
        True,
        CAMINO
    )

    pantalla.blit(
        algoritmo_texto,
        (
            x + 150,
            80
        )
    )

    if resultado is None:
        return

    y = 140

    datos = [
        (
            "Nodos explorados:",
            resultado["nodos_explorados"]
        ),
        (
            "Movimientos:",
            resultado["movimientos"]
        ),
        (
            "Costo total:",
            resultado["costo"]
        )
    ]

    for nombre, valor in datos:

        texto = fuente_pequena.render(
            nombre,
            True,
            BLANCO
        )

        pantalla.blit(
            texto,
            (
                x + 20,
                y
            )
        )

        valor_texto = fuente.render(
            str(valor),
            True,
            CAMINO
        )

        pantalla.blit(
            valor_texto,
            (
                x + 200,
                y - 4
            )
        )

        y += 40

    texto = fuente.render(
        "Camino:",
        True,
        BLANCO
    )

    pantalla.blit(
        texto,
        (
            x + 20,
            y + 10
        )
    )

    y += 45

    camino = resultado["camino"]

    linea = ""

    for i, nodo in enumerate(camino):

        if i < len(camino) - 1:
            parte = str(nodo) + " → "
        else:
            parte = str(nodo)

        if len(linea + parte) > 30:

            texto = fuente_pequena.render(
                linea,
                True,
                BLANCO
            )

            pantalla.blit(
                texto,
                (
                    x + 20,
                    y
                )
            )

            y += 22
            linea = ""

        linea += parte

    if linea:

        texto = fuente_pequena.render(
            linea,
            True,
            BLANCO
        )

        pantalla.blit(
            texto,
            (
                x + 20,
                y
            )
        )