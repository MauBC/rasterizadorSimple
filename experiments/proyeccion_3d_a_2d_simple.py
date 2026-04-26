import sys
sys.path.append(".")

import numpy as np
import cv2
import os

from src.scene_loader import cargar_escena
from src.camera import proyectar_punto


def rgb_a_bgr(color_rgb):
    r, g, b = color_rgb
    return (int(b * 255), int(g * 255), int(r * 255))


def main():
    os.makedirs("outputs", exist_ok=True)

    camara, gaussianas = cargar_escena("experiments/escena_01.json")

    width = int(camara["width"])
    height = int(camara["height"])

    imagen = np.ones((height, width, 3), dtype=np.uint8) * 255

    for i, g in enumerate(gaussianas):
        resultado = proyectar_punto(g["pos"], camara)

        if resultado is None:
            print("Gaussiana fuera de camara:", g["pos"])
            continue

        px, py, z = resultado

        if 0 <= px < width and 0 <= py < height:
            color_bgr = rgb_a_bgr(g["color"])

            cv2.circle(imagen, (px, py), 8, color_bgr, -1)

            cv2.putText(
                imagen,
                f"{i}",
                (px + 10, py - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (0, 0, 0),
                1
            )

            print(f"Gaussiana {i}: 3D {g['pos']} -> pixel {(px, py)} z={z}")

        else:
            print(f"Gaussiana {i} fuera de imagen: {(px, py)}")

    cv2.imwrite("outputs/centros_2d_json_simple.png", imagen)
    print("Imagen guardada en outputs/centros_2d_json_simple.png")


if __name__ == "__main__":
    main()