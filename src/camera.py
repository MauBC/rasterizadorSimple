import numpy as np


def normalizar(v):
    norma = np.linalg.norm(v)
    if norma < 1e-8:
        return v
    return v / norma


def construir_base_camara(position, target, up):
    forward = normalizar(target - position)
    right = normalizar(np.cross(forward, up))
    true_up = np.cross(right, forward)

    return right, true_up, forward


def mundo_a_camara(punto_mundo, camara):
    position = camara["position"]
    target = camara["target"]
    up = camara["up"]

    right, true_up, forward = construir_base_camara(position, target, up)

    relativo = punto_mundo - position

    x_cam = np.dot(relativo, right)
    y_cam = np.dot(relativo, true_up)
    z_cam = np.dot(relativo, forward)

    return np.array([x_cam, y_cam, z_cam], dtype=np.float32)


def proyectar_punto(punto_mundo, camara):
    width = int(camara["width"])
    height = int(camara["height"])
    focal = float(camara["focal"])

    punto_cam = mundo_a_camara(punto_mundo, camara)

    x, y, z = punto_cam

    if z <= 0:
        return None

    px = focal * (x / z) + width / 2
    py = -focal * (y / z) + height / 2

    return int(px), int(py), float(z)