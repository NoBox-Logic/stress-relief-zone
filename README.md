# DESTRUYEEEEEE!!! 🖐️💥

Juego interactivo controlado por gestos de mano, hecho con **OpenCV**, **MediaPipe** y **Pygame**. La cámara detecta tus manos en tiempo real y las convierte en "puños" que puedes usar para golpear objetos en pantalla (mesas, espejos, etc.) hasta romperlos. El proyecto soporta múltiples **escenarios** (fondo, objetos y música distintos), que se cambian con el teclado.

## Requisitos

- Python 3.9+
- Una cámara web
- Dependencias:
  ```bash
  pip install opencv-python mediapipe pygame
  ```

## Cómo ejecutar

```bash
python main.py
```

- El juego abre una ventana de 1280x720.
- Muestra tu mano en miniatura (esquina inferior izquierda) y superpone un ícono de mano sobre tu posición real detectada por la cámara.
- Golpea los objetos acercando tu mano a ellos; cada uno tiene una resistencia y va cambiando de aspecto visual conforme lo dañas, hasta "romperse".

## Controles

| Tecla | Acción |
|---|---|
| `1` | Cambiar al escenario 1 ("Casa") |
| `2` | Cambiar al escenario 2 ("Oficina") |
| `ESC` / `Q` | Salir del juego |

## Estructura del proyecto

```
main.py            → Punto de entrada, arranca la Aplicacion.
base.py             → Clase Aplicacion: orquesta cámara, detector, lienzo, escenarios, música y el loop principal.
camra.py            → Clase Camara: abre/lee/libera la webcam con OpenCV.
detect_manos.py      → Clase DetectorManos: usa MediaPipe para detectar manos y landmarks en cada frame.
lienzo.py            → Clase Lienzo: dibuja el fondo (imagen o negro), la miniatura de cámara, y los convierte a superficie de pygame.
escenario.py         → Clase Escenario: agrupa el fondo, la música y los objetivos de un "nivel" del juego.
objetivo.py          → Clase Objetivo: un objeto golpeable (posición, hitbox, resistencia, imágenes de daño, sonido de golpe).
Mano.py              → Clase CursorMano: el ícono que sigue la posición de tu mano en pantalla.
listar_fuentes.py    → Script auxiliar para listar las fuentes de pygame disponibles en tu sistema.
```

## Cómo funciona (resumen del flujo)

1. `Camara.leer()` obtiene un frame de la webcam.
2. `DetectorManos.detectar()` usa MediaPipe para encontrar manos y landmarks en ese frame.
3. Por cada mano detectada, se toma el landmark 9 (centro de la palma) como punto de golpe.
4. Ese punto se compara contra los `Objetivo` del escenario actual (`Escenario.colisiones()`), que revisa distancia contra el hitbox de cada uno.
5. `Lienzo` arma la imagen final (fondo + miniatura de cámara) y la muestra en la ventana.
6. Los `Objetivo` y los `CursorMano` se dibujan encima, directamente con pygame.
7. Si se presiona una tecla de escenario, `Aplicacion.cambiar_escenario()` cambia el fondo, la música y reinicia los objetivos de ese nivel.

## Escenarios

Cada `Escenario` define:
- `nombre`: se muestra en pantalla (esquina superior izquierda).
- `ruta_fondo`: imagen de fondo del nivel.
- `bgm` / `ruta_musica`: música de fondo (loop) del nivel.
- `objetivos`: lista de diccionarios, uno por cada objeto golpeable, con posición, hitbox, resistencia, las 4 imágenes de daño progresivo y el sonido de golpe.

### Agregar un escenario nuevo

1. En `base.py`, dentro de `crear_escenarios()`, copia uno de los bloques `Escenario(...)` existentes.
2. Cambia `nombre`, `ruta_fondo`, `bgm` y la lista `objetivos` (agrega tantos como quieras).
3. Agrega el nuevo escenario a la lista que retorna la función.
4. Asígnale una tecla en `self.teclas_escenario` dentro de `__init__` (ej. `pygame.K_3: 2`).

## Detalles técnicos relevantes

- **Bloqueo de golpe por mano:** cada `Objetivo` lleva un registro independiente de "espera" por cada mano (`Left`/`Right`), así una mano que está lejos no resetea accidentalmente el bloqueo de la otra mano que sigue tocando el objetivo.
- **Música de fondo:** se maneja con `pygame.mixer.music` (streaming, una sola pista a la vez), separado de los efectos de golpe que usan `pygame.mixer.Sound` (pueden sonar varios a la vez).
- **Texto en pantalla:** se dibuja con `pygame.font`, después de que el lienzo ya se mostró y los objetos ya se dibujaron, para que quede visible encima de todo.

## Assets esperados

El proyecto espera una carpeta de assets con esta estructura (ajusta la ruta base según tu carpeta, ej. `Proyecto_establecido/` o `modificaciones/`):

```
assets/
├── imagen/
│   ├── mano.png
│   ├── mano_flip.png
│   ├── fondo.png / fondo2.jpg
│   └── <objeto>_v1.png ... <objeto>_v4.png   (4 estados de daño por objeto)
└── sonido/
    ├── golpe_madera.mp3
    ├── golpe_vidrio.mp3
    └── musica/
        └── <pista_de_fondo>.mp3
```

## Próximas ideas

- Contador de puntaje / tiempo por escenario.
- Pantalla de "escenario completado" cuando todos los objetivos llegan a 0 de resistencia.
- Selector de escenario visual (no solo por teclado).
