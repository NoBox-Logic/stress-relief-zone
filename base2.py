import cv2
import pygame
from Mano import CursorMano
from camra import Camara
from detect_manos import DetectorManos
from lienzo import Lienzo
from escenario import Escenario


class Aplicacion:

    def __init__(self):
        
        pygame.font.init()
        self.fuente = pygame.font.SysFont(None, 60, italic=True)

        self.camara = Camara()

        self.detector = DetectorManos()

        pygame.init()

        self.pantalla = pygame.display.set_mode(
            (1280, 720)
        )
        pygame.display.set_caption("DESTRUYEEEEEE!!!.. Para sentirte mejor :D")

        self.lienzo = Lienzo(
            self.pantalla,
            1280,
            720
        )

        self.izq = CursorMano("modificaciones/assets/imagen/mano.png", 30)

        self.der = CursorMano("modificaciones/assets/imagen/mano_flip.png", 30)

        # Cada escenario trae su propio fondo (ruta) y sus propios objetivos.
        self.escenarios = self.crear_escenarios()
        self.indice_escenario = 0

        # Al arrancar, le pedimos al lienzo que cargue el fondo del
        # escenario inicial.
        self.lienzo.cargar_fondo(self.escenario_actual().ruta_fondo)
        self._reproducir_musica(self.escenario_actual().bgm)

        # Mapa de teclas -> índice de escenario. Agrega más teclas aquí
        # (pygame.K_4, pygame.K_5, ...) a medida que agregues escenarios.
        self.teclas_escenario = {
            pygame.K_1: 0,
            pygame.K_2: 1,
        }

    def crear_escenarios(self):

        escenario_casa = Escenario(
            bgm="modificaciones/assets/sonido/musica/Ian Post - Breaking Point - No FX.mp3",
            nombre="Casa",
            ruta_fondo="modificaciones/assets/imagen/fondo.png",
            objetivos=[
                {
                    "x": 640, "y": 560, "hitbox": 90, "resistencia": 9,
                    "v1": "modificaciones/assets/imagen/mesa_v1.png",
                    "v2": "modificaciones/assets/imagen/mesa_v2.png",
                    "v3": "modificaciones/assets/imagen/mesa_v3.png",
                    "v4": "modificaciones/assets/imagen/mesa_v4.png",
                    "audio": "modificaciones/assets/sonido/golpe_madera.mp3",
                },
                {
                    "x": 620, "y": 210, "hitbox": 60, "resistencia": 7,
                    "v1": "modificaciones/assets/imagen/espejo_v1.png",
                    "v2": "modificaciones/assets/imagen/espejo_v2.png",
                    "v3": "modificaciones/assets/imagen/espejo_v3.png",
                    "v4": "modificaciones/assets/imagen/espejo_v4.png",
                    "audio": "modificaciones/assets/sonido/golpe_vidrio.mp3",
                },
            ]
        )

        escenario_oficina = Escenario(
            bgm="modificaciones/assets/sonido/musica/xtremefreddy-bit-beats-6-5-171021.mp3",
            nombre="Oficina",
            ruta_fondo="modificaciones/assets/imagen/fondo2.jpg",
            objetivos=[
                {
                    "x": 420, "y": 380, "hitbox": 80, "resistencia": 6,
                    "v1": "modificaciones/assets/imagen/espejo_v1.png",
                    "v2": "modificaciones/assets/imagen/espejo_v2.png",
                    "v3": "modificaciones/assets/imagen/espejo_v3.png",
                    "v4": "modificaciones/assets/imagen/espejo_v4.png",
                    "audio": "modificaciones/assets/sonido/golpe_vidrio.mp3",
                },
                {
                    "x": 900, "y": 320, "hitbox": 70, "resistencia": 5,
                    "v1": "modificaciones/assets/imagen/mesa_v1.png",
                    "v2": "modificaciones/assets/imagen/mesa_v2.png",
                    "v3": "modificaciones/assets/imagen/mesa_v3.png",
                    "v4": "modificaciones/assets/imagen/mesa_v4.png",
                    "audio": "modificaciones/assets/sonido/golpe_madera.mp3",
                },
            ]
        )

        return [escenario_casa, escenario_oficina]

    def escenario_actual(self):
        return self.escenarios[self.indice_escenario]

    def _reproducir_musica(self, bgm):
        """
        Controla la música de fondo global del juego (solo puede sonar
        una a la vez, a diferencia de los efectos de golpe en Objetivo,
        que sí se superponen).
        """
        if bgm is None:
            pygame.mixer.music.stop()
            return
 
        pygame.mixer.music.load(bgm)
        # loops=-1 la repite indefinidamente; fade_ms hace que entre
        # suave en vez de arrancar de golpe.
        pygame.mixer.music.play(loops=-1)

    def cambiar_escenario(self, indice):
        if 0 <= indice < len(self.escenarios) and indice != self.indice_escenario:
            self.indice_escenario = indice
            self.escenario_actual().reiniciar()
            self.lienzo.cargar_fondo(self.escenario_actual().ruta_fondo)
            self._reproducir_musica(self.escenario_actual().bgm)

    def ejecutar(self):

        while True:

            frame = self.camara.leer()

            if frame is None:
                break

            escenario = self.escenario_actual()

            self.lienzo.limpiar()

            manos = self.detector.detectar(frame)

            manos_img = []

            for mano in manos:

                self.detector.dibujar(frame, mano)

                punto = mano["landmarks"].landmark[9]

                x = int(punto.x * 1280)
                y = int(punto.y * 720)

                if mano["label"] == "Left":
                    self.izq.actualizar(x, y)

                    if escenario.colisiones(x, y, "Left"):
                        print("Gancho izquierdo!")

                    manos_img.append(self.izq)
                else:
                    self.der.actualizar(x, y)

                    if escenario.colisiones(x, y, "Right"):
                        print("Gancho derecho!")

                    manos_img.append(self.der)

            self.lienzo.agregar_miniatura(
                frame,
                220,
                160,
                10
            )


            self.lienzo.mostrar()

            escenario.dibujar(self.pantalla)

            for mano_img in manos_img:
                mano_img.dibujar(self.pantalla)
        
        
            texto = self.fuente.render(self.escenario_actual().nombre, True, (255, 255, 255))
            self.pantalla.blit(texto, (1050, 660))
            pygame.display.flip()

            for evento in pygame.event.get():
                if evento.type == pygame.QUIT or (evento.type == pygame.KEYDOWN and evento.key in (pygame.K_ESCAPE, pygame.K_q)):
                    self.camara.liberar()
                    return

                if evento.type == pygame.KEYDOWN and evento.key in self.teclas_escenario:
                    self.cambiar_escenario(self.teclas_escenario[evento.key])
