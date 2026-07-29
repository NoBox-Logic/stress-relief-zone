import pygame

class CursorMano:

    def __init__(self, ruta_imagen, radio):
        
        self.imagen = pygame.transform.smoothscale(pygame.image.load(ruta_imagen).convert_alpha(), (80, 59.2857142857))
        #self.imagen = pygame.image.load(ruta_imagen).convert_alpha()
        self.radio = radio
        self.x = 0
        self.y = 0

    def actualizar(self, x, y):
        self.x = x
        self.y = y

    def dibujar(self, pantalla):
        pantalla.blit(
            self.imagen,
            (
                self.x - self.imagen.get_width() // 2,
                self.y - self.imagen.get_height() // 2
            )
        )