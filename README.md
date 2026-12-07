# TEG Board Analyzer

Analizador de tableros de TEG con visión por computadora. A partir de una foto del tablero detecta fichas por color y genera estadísticas de la partida.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green.svg)](https://opencv.org/)
[![NumPy](https://img.shields.io/badge/NumPy-%3C2.0.0-orange.svg)](https://numpy.org/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)

## Descripción

**TEG Board Analyzer** analiza una imagen estática de un tablero del juego TEG (Tácticas y Estrategias de Guerra). Detecta fichas de distintos colores mediante segmentación HSV, las asigna a regiones del tablero y arma un reporte del estado de la partida.

### Características

- Detección de fichas por color con segmentación HSV.
- Asignación de fichas a países o regiones del tablero.
- Calibración automática de regiones con 3 métodos: grid, clustering y contornos.
- Calibración manual con una herramienta de grilla para medir coordenadas.
- Reportes exportables a CSV y Excel.
- Visualizaciones con matplotlib.
- Exportación e importación de calibraciones en JSON.
- Notebook de Jupyter y script `ejemplo_uso.py`.

## Inicio rápido

Para empezar en pocos minutos, leé la [guía de inicio rápido](QUICKSTART.md).

### Prerrequisitos

- Python 3.8 o superior
- pip

### Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/alvarezleonardo/teg_board_analyzer.git
cd teg_board_analyzer
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

> **Importante**: el proyecto requiere NumPy < 2.0.0 por compatibilidad con OpenCV y Matplotlib. El archivo `requirements.txt` ya incluye esta restricción.

En macOS con restricciones de sistema:

```bash
pip install -r requirements.txt --break-system-packages
```

3. Abrir el notebook:

```bash
jupyter notebook teg_board_analyzer.ipynb
```

O, si preferís JupyterLab:

```bash
jupyter lab teg_board_analyzer.ipynb
```

También podés usar el script con la imagen de ejemplo incluida:

```bash
python ejemplo_uso.py imagen3.jpeg
```

## Uso básico

### 1. Preparación

Tomá una foto del tablero asegurándote de tener:

- Buena iluminación uniforme
- Ángulo perpendicular (desde arriba)
- Sin reflejos ni sombras fuertes
- Tablero completo visible

El repositorio incluye una imagen de ejemplo: `imagen3.jpeg`.

### 2. Calibración del tablero

Las siguientes funciones están definidas en el notebook.

```python
# Método 1: división en cuadrícula
regiones = calibrador_automatico('imagen3.jpeg', metodo='grid', filas=6, columnas=8)

# Método 2: clustering por color
regiones = calibrador_automatico('imagen3.jpeg', metodo='clustering', n_regiones=30)

# Método 3: detección de contornos
regiones = calibrador_automatico('imagen3.jpeg', metodo='contours', n_regiones=50)

# Con una calibración guardada
regiones = importar_regiones('mi_calibracion.json')
analyzer = TEGBoardAnalyzer('imagen3.jpeg', paises_config=regiones)

# Con la configuración manual por defecto (PAISES_TEG)
analyzer = TEGBoardAnalyzer('imagen3.jpeg')

# Herramienta para medir coordenadas sobre tu foto
herramienta_calibracion('imagen3.jpeg')
# Luego actualizá manualmente el diccionario PAISES_TEG
```

### 3. Análisis del tablero

```python
analyzer = TEGBoardAnalyzer('imagen3.jpeg')

# Analizar tablero
analyzer.analizar_tablero()

# Visualizar resultados
analyzer.visualizar_resultados()

# Generar reporte
df = analyzer.generar_reporte_dataframe()
df.to_csv('reporte_teg.csv')
```

## Cómo funciona

```
Imagen del tablero
    |
Calibración automática (opcional)
    - Grid: división en cuadrícula
    - Clustering: K-Means por color
    - Contours: detección de bordes
    |
Conversión a espacio HSV
    |
Segmentación por color
    |
Limpieza morfológica
    |
Detección de contornos
    |
Cálculo de centroides
    |
Asignación a países o regiones
    |
Reporte y visualización
```

### Técnicas utilizadas

- **Calibración automática**: grid, K-Means clustering y detección de bordes Canny.
- **Segmentación HSV**: aislamiento de cada color de ficha.
- **Morfología matemática**: erosión y dilatación para eliminar ruido.
- **Detección de contornos**: identificación de regiones conectadas (fichas).
- **Momentos de imagen**: cálculo de centroides para ubicar cada ficha.
- **Mapeo espacial**: asignación de coordenadas a regiones del tablero.

## Ejemplo de salida

### Reporte por país

Ejemplo ilustrativo del formato del reporte (los valores son de muestra):

| País | Continente | Rojo | Azul | Verde | Total |
|------|------------|------|------|-------|-------|
| Brasil | America del Sur | 5 | 0 | 2 | 7 |
| Argentina | America del Sur | 4 | 0 | 0 | 4 |
| México | America del Norte | 0 | 3 | 1 | 4 |

### Gráficos generados

- Barras: fichas por color
- Torta: distribución porcentual
- Horizontal: fichas por continente

## Configuración avanzada

### Ajustar la detección de colores

Modificá los rangos HSV en el diccionario `COLORES_FICHAS`:

```python
COLORES_FICHAS = {
    'Rojo': {
        'lower': np.array([0, 100, 100]),    # H, S, V mínimos
        'upper': np.array([10, 255, 255])    # H, S, V máximos
    }
}
```

### Calibrar regiones de países

Definí las coordenadas rectangulares de cada país:

```python
PAISES_TEG = {
    'Argentina': {
        'region': (100, 600, 300, 800),  # x_min, y_min, x_max, y_max
        'continente': 'America del Sur'
    }
}
```

### Ajustar el filtro de área

Para descartar ruido, aumentá `self.area_minima` en la clase `TEGBoardAnalyzer`.

## Estructura del proyecto

```
teg_board_analyzer/
├── teg_board_analyzer.ipynb    # Notebook principal con el análisis completo
├── ejemplo_uso.py              # Script standalone de ejemplo
├── imagen3.jpeg                # Imagen de ejemplo
├── requirements.txt            # Dependencias Python
├── README.md                   # Documentación principal
├── QUICKSTART.md               # Guía de inicio rápido
├── LICENSE                     # Licencia MIT
├── .gitignore
│
├── ejemplos/
│   └── README.md               # Guía para tomar fotos y casos de uso
│
└── docs/
    ├── calibracion.md          # Guía de calibración
    └── troubleshooting.md      # Solución de problemas
```

## Dependencias

| Librería | Uso |
|----------|-----|
| **OpenCV** (opencv-python-headless) | Procesamiento y análisis de imágenes |
| **NumPy** (>= 1.20, < 2.0) | Operaciones matriciales |
| **Matplotlib** | Visualización y gráficos |
| **Pandas** | Análisis y reportes de datos |
| **Scikit-learn** | Clustering (calibración automática) |
| **Scikit-image** | Análisis avanzado de imágenes |
| **Pillow** | Carga y manipulación de imágenes |
| **openpyxl** | Exportación a Excel |

Las versiones mínimas exactas están en [requirements.txt](requirements.txt).

> **Compatibilidad**: NumPy 2.x no es compatible con este proyecto. Usá versiones 1.20.0 a 1.26.4.

## Solución de problemas

Para más detalle, consultá [docs/troubleshooting.md](docs/troubleshooting.md).

### Error: "module compiled using NumPy 1.x cannot be run in NumPy 2.x"

```bash
pip uninstall numpy -y
pip install "numpy>=1.20.0,<2.0.0"
```

### No detecta fichas de un color

- Ajustá los rangos HSV en `COLORES_FICHAS`.
- Ejecutá con `mostrar_debug=True` para ver la máscara.
- Verificá la iluminación de la foto.

### Fichas asignadas a un país incorrecto

Recalibrá las coordenadas usando `herramienta_calibracion()`.

### Detecta ruido como fichas

Aumentá `self.area_minima` en la clase `TEGBoardAnalyzer` o mejorá la calidad de la foto (menos sombras y reflejos).

### Análisis muy lento

Reducí el tamaño de la imagen antes del análisis.

## Ideas a futuro

- [ ] Detección sin calibración manual
- [ ] Reconocimiento de números en fichas (OCR)
- [ ] Seguimiento entre fotos de la misma partida
- [ ] Detección automática de bordes y perspectiva del tablero
- [ ] Soporte para diferentes versiones del juego
- [ ] Análisis de cartas de territorio

## Contribuciones

Las contribuciones son bienvenidas:

1. Hacé un fork del repositorio.
2. Creá una rama (`git checkout -b feature/mejora`).
3. Commiteá tus cambios (`git commit -m 'Agregar nueva característica'`).
4. Pusheá la rama (`git push origin feature/mejora`).
5. Abrí un Pull Request.

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

## Autor

**Leo Alvarez** - [@alvarezleonardo](https://github.com/alvarezleonardo)

Para bugs o sugerencias, abrí un [issue](https://github.com/alvarezleonardo/teg_board_analyzer/issues).

## Conceptos de visión por computadora

El proyecto sirve como introducción práctica a:

- Segmentación de imágenes por color
- Espacios de color (RGB, HSV)
- Morfología matemática
- Detección y análisis de contornos
- Cálculo de momentos de imagen
- Procesamiento de imágenes con OpenCV
- Análisis de datos con Pandas

## Recursos adicionales

- [Documentación de OpenCV](https://docs.opencv.org/)
- [Tutorial de espacios de color](https://opencv-python-tutroals.readthedocs.io/en/latest/py_tutorials/py_imgproc/py_colorspaces/py_colorspaces.html)
- [Guía de morfología matemática](https://docs.opencv.org/master/d9/d61/tutorial_py_morphological_ops.html)
- [Análisis de contornos](https://docs.opencv.org/master/dd/d49/tutorial_py_contour_features.html)
