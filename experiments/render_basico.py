import numpy as np
import cv2
import os


def proyectar(p, focal, width, height):
    x, y, z = p

    if z <= 0:
        return None

    px = focal * (x / z) + width / 2
    py = focal * (y / z) + height / 2

    return int(px), int(py)


def gaussiana(dx, dy, sigma):
    return np.exp(-(dx**2 + dy**2) / (2 * sigma**2))


def main():
    os.makedirs("outputs", exist_ok=True)

    width, height = 512, 512
    focal = 400

    imagen = np.zeros((height, width, 3), dtype=np.float32)

    gaussianas = [
        {"pos": np.array([0.0, 0.0, 3.0]), "color": np.array([1, 0, 0]), "sigma": 25},
        {"pos": np.array([0.5, 0.0, 4.0]), "color": np.array([0, 1, 0]), "sigma": 30},
        {"pos": np.array([-0.5, 0.2, 2.5]), "color": np.array([0, 0, 1]), "sigma": 20},
    ]

    for g in gaussianas:

        centro = proyectar(g["pos"], focal, width, height)

        if centro is None:
            continue

        cx, cy = centro

        for x in range(cx - 100, cx + 100):
            for y in range(cy - 100, cy + 100):

                if 0 <= x < width and 0 <= y < height:

                    dx = x - cx
                    dy = y - cy

                    val = gaussiana(dx, dy, g["sigma"])

                    imagen[y, x] += val * g["color"]

    imagen = np.clip(imagen * 255, 0, 255).astype(np.uint8)

    cv2.imwrite("outputs/render_basico.png", imagen)
    print("Render guardado en outputs/render_basico.png")


if __name__ == "__main__":
    main()