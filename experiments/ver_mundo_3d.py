import sys
sys.path.append(".")

import open3d as o3d
import numpy as np

from src.scene_loader import cargar_escena


def crear_linea(p1, p2, color):
    lineas = o3d.geometry.LineSet()
    lineas.points = o3d.utility.Vector3dVector([p1, p2])
    lineas.lines = o3d.utility.Vector2iVector([[0, 1]])
    lineas.colors = o3d.utility.Vector3dVector([color])
    return lineas


def rotacion_z(grados):
    theta = np.deg2rad(grados)
    c = np.cos(theta)
    s = np.sin(theta)

    return np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ], dtype=np.float32)


def crear_elipsoide(pos, scale, rotation, color):
    esfera = o3d.geometry.TriangleMesh.create_sphere(radius=1.0, resolution=24)
    esfera.compute_vertex_normals()

    S = np.diag(scale)
    R = rotacion_z(rotation[2])

    transform = np.eye(4)
    transform[:3, :3] = R @ S
    transform[:3, 3] = pos

    esfera.transform(transform)
    esfera.paint_uniform_color(color)

    return esfera


def crear_punto(pos, color, radio=0.08):
    esfera = o3d.geometry.TriangleMesh.create_sphere(radius=radio)
    esfera.translate(pos)
    esfera.paint_uniform_color(color)
    return esfera


def main():
    camara, gaussianas = cargar_escena("experiments/escena_01.json")

    objetos = []

    ejes = o3d.geometry.TriangleMesh.create_coordinate_frame(size=1.0)
    objetos.append(ejes)

    cam_pos = camara["position"]
    cam_target = camara["target"]

    camara_obj = crear_punto(cam_pos, [0, 0, 0], 0.12)
    target_obj = crear_punto(cam_target, [1, 1, 0], 0.06)
    linea_dir = crear_linea(cam_pos, cam_target, [0, 0, 0])

    objetos.append(camara_obj)
    objetos.append(target_obj)
    objetos.append(linea_dir)

    for g in gaussianas:
        objetos.append(
            crear_elipsoide(
                g["pos"],
                g["scale"],
                g["rotation"],
                g["color"]
            )
        )

    o3d.visualization.draw_geometries(objetos)


if __name__ == "__main__":
    main()