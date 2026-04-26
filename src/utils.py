import cv2
import numpy as np
import os


def guardar_imagen_rgb(ruta, imagen_float):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)

    salida = np.clip(imagen_float * 255, 0, 255).astype(np.uint8)
    salida = cv2.cvtColor(salida, cv2.COLOR_RGB2BGR)

    cv2.imwrite(ruta, salida)