import cv2

class Camara:

    def __init__(self):
        self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            print("No se pudo abrir la cámara.")

    def leer(self):
        ok, frame = self.cap.read()

        if not ok:
            return None

        return cv2.flip(frame, 1)

    def liberar(self):
        self.cap.release()