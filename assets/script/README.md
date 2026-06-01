# Scripts para Generación de GIFs

Este directorio contiene scripts para generar las animaciones GIF utilizadas en la documentación del Kubi Desk Pet.

## create_smooth_gifs.py

Script principal para generar los GIFs de ensamblaje y rotación 3D.

### Uso

Desde la raíz del repositorio wiki:

```bash
python3 assets/script/create_smooth_gifs.py
```

### Archivos Generados

El script genera dos archivos GIF en `assets/`:

- **assembly_animation.gif** - Animación del proceso de ensamblaje (Step1 → Step10)
- **rotation_animation.gif** - Animación de rotación 3D del modelo

### Personalización

Puedes ajustar las duraciones de cada frame editando las listas de duraciones en el script:

```python
# Duraciones para assembly (en milisegundos)
assembly_durations = [
    800,   # Step1-1
    600,   # Step1-2
    # ... etc
]

# Duración para rotación (en milisegundos)
frame_duration = 550
```

### Características

- ✅ Ordenamiento natural de archivos (Step1, Step2, ..., Step10)
- ✅ Centrado automático de imágenes en fondo blanco
- ✅ Normalización de tamaños (todas las imágenes al mismo tamaño)
- ✅ Duraciones variables por frame
- ✅ Loop continuo sin pausas

### Requisitos

```bash
pip install Pillow
```

### Carpetas de Entrada

- `assets/Assemble/` - Imágenes del proceso de ensamblaje
- `assets/General/` - Imágenes para rotación 3D (Front.png, Right.png, Back.png, Isometric.png, Top.png)
