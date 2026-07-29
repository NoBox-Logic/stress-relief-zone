import cv2
import numpy as np
import pygame


class Lienzo:

    def __init__(self, pantalla, ancho, alto):

        self.ancho = ancho
        self.alto = alto
        self.pantalla = pantalla
        self.imagen = None
        self.fondo = None 

    def cargar_fondo(self, ruta):

        img = cv2.imread(ruta)

        if img is None:
            print(f"No se pudo cargar la imagen de fondo: {ruta}")
            self.fondo = None
            return False

        self.fondo = cv2.resize(img, (self.ancho, self.alto))
        return True


    def quitar_fondo(self):
        """Elimina la imagen de fondo (vuelve a lienzo negro)."""
        self.fondo = None

    def limpiar(self):

        if self.fondo is not None:
            self.imagen = self.fondo.copy()
        else:
            self.imagen = np.zeros(
                (self.alto, self.ancho, 3),
                dtype=np.uint8
            )

    def dibujar_punto(self, x, y, img, radio):

        cv2.circle(self.imagen, (x, y), radio, img, -1)

        cv2.circle(
            self.imagen,
            (x, y),
            radio + 4,
            (50, 50, 250),
            2
        )

    def agregar_miniatura(self, frame, ancho, alto, margen):

        mini = cv2.resize(frame, (ancho, alto))

        x = margen
        y = self.alto - alto - margen

        self.imagen[y:y+alto, x:x+ancho] = mini

        cv2.rectangle(
            self.imagen,
            (x, y),
            (x+ancho, y+alto),
            (250, 150, 200),
            2
        )

    def mostrar(self):

        frame_rgb = cv2.cvtColor(self.imagen, cv2.COLOR_BGR2RGB)
        superficie = pygame.surfarray.make_surface(frame_rgb.swapaxes(0, 1))
        self.pantalla.blit(superficie, (0, 0))
