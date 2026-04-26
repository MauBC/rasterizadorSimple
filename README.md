
# rasterizadorSimple

Rasterizador simple inspirado en Gaussian Splatting, creado con fines educativos.

El objetivo del proyecto es entender como una escena 3D formada por gaussianas puede proyectarse y renderizarse como una imagen 2D.

## Conceptos implementados

- Lectura de una escena desde JSON.
- Visualizacion del mundo 3D.
- Camara con posicion, target y vector up.
- Transformacion mundo a camara.
- Proyeccion perspectiva 3D a 2D.
- Gaussianas 3D representadas como elipsoides.
- Proyeccion de gaussianas como elipses 2D.
- Escalado segun profundidad.
- Ordenamiento por profundidad.
- Alpha blending.
- Render final en imagen 2D.

## Estructura del proyecto

```txt
rasterizadorSimple/
├── src/
│   ├── camera.py
│   ├── gaussian.py
│   ├── renderer.py
│   ├── scene_loader.py
│   └── utils.py
│
├── experiments/
│   ├── escena_01.json
│   ├── ver_mundo_3d_json.py
│   └── render_desde_json.py
│
├── outputs/
├── main.py
├── requirements.txt
└── README.md
```

## Carpeta src

### src/scene_loader.py

Lee el archivo JSON de la escena.

Carga:

* La camara.
* Las gaussianas.
* Posiciones.
* Colores.
* Escalas.
* Rotaciones.
* Opacidad.

Convierte los datos del JSON a estructuras utiles para Python y NumPy.

### src/camera.py

Contiene la logica de la camara.

Se encarga de:

* Construir los ejes de la camara.
* Convertir puntos del mundo 3D al sistema de la camara.
* Proyectar puntos 3D a coordenadas 2D de la imagen.

Flujo:

```txt
punto en mundo 3D -> punto en camara -> pixel 2D
```
### src/gaussian.py

Contiene la funcion matematica de la gaussiana eliptica 2D.

Sirve para calcular cuanto aporta una gaussiana a cada pixel.

La idea es:

```txt
cerca del centro -> mucha contribucion
lejos del centro -> poca contribucion
```

### src/renderer.py

Es el nucleo del rasterizador.

Hace lo siguiente:

1. Recibe la camara y las gaussianas.
2. Proyecta cada gaussiana a la imagen.
3. Calcula su tamaño en pantalla.
4. Ordena las gaussianas por profundidad.
5. Rasteriza cada gaussiana como una elipse 2D.
6. Mezcla colores usando alpha blending.
7. Devuelve la imagen final.

### src/utils.py

Contiene funciones auxiliares.

Por ejemplo:

* Guardar imagenes.
* Convertir imagen RGB al formato usado por OpenCV.

## Carpeta experiments

### experiments/escena_01.json

Define la escena de prueba.

Incluye la camara:

```json
{
  "position": [0.0, 0.0, 0.0],
  "target": [0.0, 0.0, 1.0],
  "up": [0.0, 1.0, 0.0],
  "width": 512,
  "height": 512,
  "focal": 400
}
```

Y una lista de gaussianas:

```json
{
  "position": [x, y, z],
  "color": [r, g, b],
  "scale": [sx, sy, sz],
  "rotation": [rx, ry, rz],
  "opacity": alpha
}
```

### experiments/ver_mundo_3d_json.py

Visualiza el mundo 3D usando Open3D.

Muestra:

* Las gaussianas como elipsoides.
* La posicion de la camara.
* El punto hacia donde mira la camara.
* La linea de direccion de la camara.
* Los ejes del mundo 3D.

Este experimento sirve para entender la escena antes de renderizarla.

Ejecutar:

```bash
python experiments/ver_mundo_3d_json.py
```

### experiments/render_desde_json.py

Renderiza la imagen final desde la camara definida en el JSON.

Flujo:

```txt
escena JSON -> camara -> proyeccion -> rasterizacion -> imagen 2D
```

Genera:

```txt
outputs/render_desde_json.png
```

Ejecutar:

```bash
python experiments/render_desde_json.py
```

## Instalacion

Crear entorno virtual o conda:

```bash
conda create -n rasterizador python=3.10
conda activate rasterizador
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Generar requirements.txt

Desde el entorno activo:

```bash
pip freeze > requirements.txt
```

## Ejecucion

Ver mundo 3D:

```bash
python experiments/ver_mundo_3d_json.py
```

Renderizar imagen:

```bash
python experiments/render_desde_json.py
```

## Relacion con Gaussian Splatting

Este proyecto implementa una version simplificada del rasterizador usado en Gaussian Splatting.

En Gaussian Splatting real:

* Hay millones de gaussianas.
* Se usa CUDA/C++ para rendimiento.
* Las gaussianas tienen covarianza 3D completa.
* Se usan spherical harmonics para color dependiente de vista.
* El rasterizador es diferenciable.
* Se entrena comparando renders con imagenes reales.

En este proyecto solo se implementa la parte educativa:

```txt
gaussianas 3D -> proyeccion -> elipses 2D -> alpha blending -> imagen
```

## Limitaciones

Este proyecto no incluye:

* Entrenamiento.
* Gradientes.
* PyTorch.
* CUDA.
* Spherical Harmonics.
* Densificacion.
* Pruning.
* Rasterizador optimizado por tiles.
* Covarianza 3D completa.

## Objetivo educativo

El objetivo principal es entender:

* Donde estan las gaussianas en el mundo 3D.
* Donde esta la camara.
* Como se proyecta una gaussiana 3D a la imagen.
* Como una gaussiana afecta varios pixeles.
* Como se mezclan varias gaussianas mediante alpha blending.
* Por que el orden por profundidad importa.


