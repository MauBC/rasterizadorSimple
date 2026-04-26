import numpy as np

from src.camera import proyectar_punto
from src.gaussian import evaluar_gaussiana_eliptica


def rasterizar_gaussiana(imagen, transmitancia, cx, cy, color, opacity, sigma_x, sigma_y, angulo):
    height, width, _ = imagen.shape

    radio = int(3 * max(sigma_x, sigma_y))

    for y in range(cy - radio, cy + radio + 1):
        for x in range(cx - radio, cx + radio + 1):

            if 0 <= x < width and 0 <= y < height:
                dx = x - cx
                dy = y - cy

                peso = evaluar_gaussiana_eliptica(dx, dy, sigma_x, sigma_y, angulo)
                alpha = opacity * peso
                alpha = np.clip(alpha, 0.0, 0.99)

                imagen[y, x] += transmitancia[y, x] * alpha * color
                transmitancia[y, x] *= (1.0 - alpha)


def renderizar(camara, gaussianas):
    width = int(camara["width"])
    height = int(camara["height"])
    focal = float(camara["focal"])

    imagen = np.zeros((height, width, 3), dtype=np.float32)
    transmitancia = np.ones((height, width), dtype=np.float32)

    proyectadas = []

    for g in gaussianas:
        resultado = proyectar_punto(g["pos"], camara)

        if resultado is None:
            continue

        cx, cy, z = resultado

        # Escala 3D a tamano en pantalla
        sigma_x = max(1.0, focal * g["scale"][0] / z)
        sigma_y = max(1.0, focal * g["scale"][1] / z)

        angulo = float(g["rotation"][2])

        proyectadas.append({
            **g,
            "cx": cx,
            "cy": cy,
            "z": z,
            "sigma_x": sigma_x,
            "sigma_y": sigma_y,
            "angulo": angulo
        })

    # Adelante hacia atras
    proyectadas.sort(key=lambda g: g["z"])

    for g in proyectadas:
        rasterizar_gaussiana(
            imagen,
            transmitancia,
            g["cx"],
            g["cy"],
            g["color"],
            g["opacity"],
            g["sigma_x"],
            g["sigma_y"],
            g["angulo"]
        )

    return imagen, transmitancia, proyectadas