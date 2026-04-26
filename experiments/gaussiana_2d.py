import numpy as np
import cv2
import os


def gaussiana(dx, dy, sigma):
    return np.exp(-(dx**2 + dy**2) / (2 * sigma**2))


def main():
    os.makedirs("outputs", exist_ok=True)

    width, height = 512, 512
    imagen = np.zeros((height, width, 3), dtype=np.float32)

    # centro de la gaussiana
    cx, cy = 256, 256

    sigma = 30  # controla el tamaño

    color = np.array([1.0, 0.0, 0.0])  # rojo

    # recorrer vecindad
    for x in range(cx - 100, cx + 100):
        for y in range(cy - 100, cy + 100):

            if 0 <= x < width and 0 <= y < height:

                dx = x - cx
                dy = y - cy

                valor = gaussiana(dx, dy, sigma)

                imagen[y, x] += valor * color

    # normalizar a 0-255
    imagen = np.clip(imagen * 255, 0, 255).astype(np.uint8)

    cv2.imwrite("outputs/gaussiana.png", imagen)
    print("Imagen guardada en outputs/gaussiana.png")


if __name__ == "__main__":
    main()