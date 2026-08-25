import pygame

ANCHO_CELDA = 60
ALTO_CELDA = 60
ANCHO_PANEL = 400

FPS = 60

NEGRO = (20, 20, 20)
BLANCO = (245, 245, 245)
GRIS = (150, 150, 150)
GRIS_OSCURO = (50, 50, 50)
VERDE = (70, 200, 100)
ROJO = (220, 80, 80)
AZUL = (80, 140, 230)
AMARILLO = (240, 210, 70)
NARANJA = (240, 150, 60)
MORADO = (170, 100, 220)

EXPLORADO = (100, 170, 230)
CAMINO = (255, 220, 70)

def inicializarVentana(laberinto):
    ancho_laberinto = len(laberinto[0]) * ANCHO_CELDA
    alto_laberinto = len(laberinto) * ALTO_CELDA
    ancho_ventana = ancho_laberinto + ANCHO_PANEL
    alto_ventana = max(alto_laberinto, 650)

    pygame.init()

    pantalla = pygame.display.set_mode(
        (ancho_ventana, alto_ventana)
    )

    pygame.display.set_caption(
        "Resolución de Laberintos"
    )

    reloj = pygame.time.Clock()

    fuente = pygame.font.SysFont(
        "Arial",
        22
    )

    fuente_grande = pygame.font.SysFont(
        "Arial",
        30,
        bold=True
    )

    fuente_pequena = pygame.font.SysFont(
        "Arial",
        16
    )

    return (
        pantalla,
        reloj,
        fuente,
        fuente_grande,
        fuente_pequena,
        ancho_laberinto,
        alto_laberinto,
        ancho_ventana,
        alto_ventana
    )