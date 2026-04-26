import sys
sys.path.append(".")

from src.scene_loader import cargar_escena
from src.renderer import renderizar
from src.utils import guardar_imagen_rgb


def main():
    camara, gaussianas = cargar_escena("experiments/escena_01.json")

    imagen, transmitancia, proyectadas = renderizar(camara, gaussianas)

    for i, g in enumerate(proyectadas):
        print(
            f"Gaussiana {i}: pos={g['pos']} pixel=({g['cx']},{g['cy']}) "
            f"z={g['z']:.2f} sigma=({g['sigma_x']:.2f},{g['sigma_y']:.2f}) "
            f"angulo={g['angulo']:.2f}"
        )

    guardar_imagen_rgb("outputs/render_desde_json.png", imagen)

    print("Render guardado en outputs/render_desde_json.png")


if __name__ == "__main__":
    main()