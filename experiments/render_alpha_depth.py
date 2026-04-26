import numpy as np
import cv2
import os
import sys
sys.path.append(".")
from src.scene_loader import cargar_escena

def proyectar(p, focal, width, height):
    x, y, z = p

    if z <= 0:
        return None

    px = focal * (x / z) + width / 2
    py = focal * (y / z) + height / 2

    return int(px), int(py), z


def gaussiana(dx, dy, sigma):
    return np.exp(-(dx**2 + dy**2) / (2 * sigma**2))


def rasterizar_gaussiana(imagen, transmitancia, cx, cy, color, opacity, sigma):
    height, width, _ = imagen.shape
    radio = int(3 * sigma)

    for y in range(cy - radio, cy + radio + 1):
        for x in range(cx - radio, cx + radio + 1):

            if 0 <= x < width and 0 <= y < height:
                dx = x - cx
                dy = y - cy

                peso = gaussiana(dx, dy, sigma)
                alpha = opacity * peso
                alpha = np.clip(alpha, 0.0, 0.99)

                imagen[y, x] += transmitancia[y, x] * alpha * color
                transmitancia[y, x] *= (1.0 - alpha)


def main():
    os.makedirs("outputs", exist_ok=True)

    camara, gaussianas = cargar_escena("experiments/escena_01.json")

    width = camara["width"]
    height = camara["height"]
    focal = camara["focal"]

    imagen = np.zeros((height, width, 3), dtype=np.float32)
    transmitancia = np.ones((height, width), dtype=np.float32)



    proyectadas = []

    for g in gaussianas:
        resultado = proyectar(g["pos"], focal, width, height)

        if resultado is None:
            continue

        cx, cy, z = resultado
        proyectadas.append({**g, "cx": cx, "cy": cy, "z": z})

    # Importante: de menor z a mayor z = de adelante hacia atras
    proyectadas.sort(key=lambda g: g["z"])

    for g in proyectadas:
        print("Renderizando:", g["pos"], "pixel:", (g["cx"], g["cy"]), "z:", g["z"])
        rasterizar_gaussiana(
            imagen,
            transmitancia,
            g["cx"],
            g["cy"],
            g["color"],
            g["opacity"],
            g["sigma"]
        )

    salida = np.clip(imagen * 255, 0, 255).astype(np.uint8)
    salida = cv2.cvtColor(salida, cv2.COLOR_RGB2BGR)

    cv2.imwrite("outputs/render_alpha_depth.png", salida)
    print("Render guardado en outputs/render_alpha_depth.png")


if __name__ == "__main__":
    main()