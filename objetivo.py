import pygame

class Objetivo:

    def __init__(self, x, y, hitbox, resistencia, v1, v2, v3, v4, audio):
        self.x = x
        self.y = y
        self.hb = hitbox
        self.re = resistencia
        self.v1 = v1
        self.v2 = v2
        self.v3 = v3
        self.v4 = v4
        self.audio = pygame.mixer.Sound(audio)

        self.est =self.re
        self.espera = {}
        
        
    def estado(self):
        if self.re <= 0:
            self.look = pygame.image.load(self.v4).convert_alpha()
            return self.look
        elif self.re <= ((self.est/3)*2):
            self.look = pygame.image.load(self.v3).convert_alpha()
            return self.look
        elif self.re >= ((self.est/3)*2) and (self.re < self.est):
            self.look = pygame.image.load(self.v2).convert_alpha()
            return self.look 
        else:
            self.look = pygame.image.load(self.v1).convert_alpha()
            return self.look
        
        
    def colision(self, x, y, mano="default"):
        distancia = ((x-self.x)**2 + (y-self.y)**2)**0.5
        
        permiso = self.espera.get(mano, True)
        
        if distancia < self.hb and permiso:
            self.re -= 1
            self.audio.play()
            self.espera[mano] = False
            return True
        
        if distancia >= self.hb:
            self.espera[mano] = True
        
        return False
    
    def dibujar(self, pantalla):
        self.estado()
        imagen = self.look.get_rect(center=(self.x, self.y))
        pantalla.blit(self.look, imagen)