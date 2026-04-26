import json
import numpy as np


def cargar_escena(ruta_json):
    with open(ruta_json, "r", encoding="utf-8") as archivo:
        data = json.load(archivo)

    camara = data["camera"]
    camara["position"] = np.array(camara["position"], dtype=np.float32)
    camara["target"] = np.array(camara["target"], dtype=np.float32)
    camara["up"] = np.array(camara["up"], dtype=np.float32)

    gaussianas = []

    for g in data["gaussians"]:
        gaussianas.append({
            "pos": np.array(g["position"], dtype=np.float32),
            "color": np.array(g["color"], dtype=np.float32),
            "scale": np.array(g["scale"], dtype=np.float32),
            "rotation": np.array(g["rotation"], dtype=np.float32),
            "opacity": float(g["opacity"])
        })

    return camara, gaussianas