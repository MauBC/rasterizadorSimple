import numpy as np


def evaluar_gaussiana_eliptica(dx, dy, sigma_x, sigma_y, angulo_grados):
    theta = np.deg2rad(angulo_grados)

    cos_t = np.cos(theta)
    sin_t = np.sin(theta)

    # Rotar el pixel al sistema local de la elipse
    x_local = cos_t * dx + sin_t * dy
    y_local = -sin_t * dx + cos_t * dy

    valor = np.exp(
        -0.5 * (
            (x_local ** 2) / (sigma_x ** 2) +
            (y_local ** 2) / (sigma_y ** 2)
        )
    )

    return valor