import mediapipe as mp


class DetectorManos:

    def __init__(self):

        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )

    def detectar(self, frame):

        rgb = frame[:, :, ::-1]

        resultado = self.hands.process(rgb)

        manos = []

        if resultado.multi_hand_landmarks:

            for i, hand in enumerate(resultado.multi_hand_landmarks):

                etiqueta = resultado.multi_handedness[i].classification[0].label

                manos.append({
                    "label": etiqueta,
                    "landmarks": hand
                })

        return manos

    def dibujar(self, frame, mano):

        self.mp_draw.draw_landmarks(
            frame,
            mano["landmarks"],
            self.mp_hands.HAND_CONNECTIONS
        )