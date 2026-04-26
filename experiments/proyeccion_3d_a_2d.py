import sys
sys.path.append(".")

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
    focal = float(camara["focal"])

    imagen = 255 * __import__("numpy").ones((height, width, 3), dtype=__import__("numpy").uint8)

    for i, g in enumerate(gaussianas):
        resultado = proyectar_punto(g["pos"], camara)

        if resultado is None:
            print("Gaussiana fuera de camara:", g["pos"])
            continue

        px, py, z = resultado

        if 0 <= px < width and 0 <= py < height:
            color_bgr = rgb_a_bgr(g["color"])

            sigma_x = max(1.0, focal * g["scale"][0] / z)
            sigma_y = max(1.0, focal * g["scale"][1] / z)

            cv2.circle(imagen, (px, py), 4, color_bgr, -1)

            cv2.ellipse(
                imagen,
                (px, py),
                (int(sigma_x), int(sigma_y)),
                float(g["rotation"][2]),
                0,
                360,
                color_bgr,
                1
            )

            cv2.putText(
                imagen,
                f"{i}",
                (px + 10, py - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.45,
                (0, 0, 0),
                1
            )

            print(
                f"Gaussiana {i}: pixel=({px},{py}) z={z:.2f} "
                f"sigma=({sigma_x:.2f},{sigma_y:.2f})"
            )
        else:
            print(f"Gaussiana {i} fuera de imagen: {(px, py)}")

    cv2.imwrite("outputs/centros_2d_json.png", imagen)
    print("Imagen guardada en outputs/centros_2d_json.png")


if __name__ == "__main__":
    main()