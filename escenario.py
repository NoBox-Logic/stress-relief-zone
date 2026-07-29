from objetivo import Objetivo
import pygame

class Escenario:
    """
    Representa un "nivel" del juego: sabe la ruta de su fondo y tiene su
    propia lista de objetivos (mesa, espejo, etc). El fondo en sí lo carga
    y lo guarda el Lienzo (con cargar_fondo), no el Escenario.
    """

    def __init__(self, bgm, nombre, ruta_fondo, objetivos):
        """
        nombre: nombre del escenario (por si se quiere mostrar en pantalla)
        ruta_fondo: ruta a la imagen de fondo del escenario
        objetivos: lista de diccionarios con los parámetros de cada Objetivo,
                   por ejemplo:
                   {
                       "x": 640, "y": 560, "hitbox": 90, "resistencia": 9,
                       "v1": "ruta_v1.png", "v2": "ruta_v2.png",
                       "v3": "ruta_v3.png", "v4": "ruta_v4.png",
                       "audio": "ruta_audio.mp3"
                   }
        """
        self.bgm = bgm
        self.nombre = nombre
        self.ruta_fondo = ruta_fondo
        self.objetivos_config = objetivos
        self.objetivos = []
        self.crear_objetivos()

    def crear_objetivos(self):
        self.objetivos = [
            Objetivo(
                cfg["x"], cfg["y"], cfg["hitbox"], cfg["resistencia"],
                cfg["v1"], cfg["v2"], cfg["v3"], cfg["v4"], cfg["audio"]
            )
            for cfg in self.objetivos_config
        ]

    def reiniciar(self):
        """Vuelve a poner todos los objetivos del escenario como nuevos."""
        self.crear_objetivos()

    def colisiones(self, x, y, mano="default"):
        """
        Revisa la colisión contra todos los objetivos del escenario.
        Devuelve True si golpeó a alguno.
        """
        golpeo = False
        for objetivo in self.objetivos:
            if objetivo.colision(x, y, mano):
                golpeo = True
        return golpeo

    def dibujar(self, pantalla):
        for objetivo in self.objetivos:
            objetivo.dibujar(pantalla)
