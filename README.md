# 🎲 TEG Board Analyzer

Analizador automático de tableros de TEG usando visión por computadora para detectar fichas y generar estadísticas de partida en tiempo real.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.0+-green.svg)](https://opencv.org/)
[![NumPy](https://img.shields.io/badge/NumPy-%3C2.0.0-orange.svg)](https://numpy.org/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](https://jupyter.org/)
[![CI](https://github.com/leoalvarez/teg-board-analyzer/workflows/Python%20CI/badge.svg)](https://github.com/leoalvarez/teg-board-analyzer/actions)
[![Code style: PEP8](https://img.shields.io/badge/code%20style-PEP8-brightgreen.svg)](https://www.python.org/dev/peps/pep-0008/)

## 📋 Descripción

**TEG Board Analyzer** es un sistema de análisis automático para el juego de mesa TEG (Tácticas y Estrategias de Guerra). Utiliza técnicas de **visión por computadora** para detectar fichas de diferentes colores sobre el tablero y generar reportes estadísticos detallados del estado de la partida.

### ✨ Características Principales

- 🎯 **Detección automática de fichas** por color usando segmentación HSV
- 📍 **Asignación inteligente** de fichas a países del tablero
- 🤖 **Calibración automática** con 3 métodos: grid, clustering y contornos
- 📊 **Reportes detallados** exportables en CSV y Excel
- 📈 **Visualizaciones interactivas** con matplotlib
- 🗺️ **Análisis por continente** y distribución territorial
- 🔧 **Sistema de calibración** manual y automático adaptable
- 🐍 **Jupyter Notebook** documentado y listo para usar
- 🎨 **Detección robusta** ante variaciones de iluminación
- 💾 **Exportación/importación** de calibraciones en JSON

## 🚀 Inicio Rápido

> **⚡ ¿Primera vez?** Lee la [Guía de Inicio Rápido (QUICKSTART.md)](QUICKSTART.md) para empezar en 5 minutos.

### Prerrequisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación

1. **Clonar el repositorio**leoalvarez/teg-board-analyzer.git
cd teg-board-analyzer
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

> ⚠️ **Importante**: Este proyecto requiere NumPy < 2.0.0 por compatibilidad con OpenCV/Matplotlib. El archivo `requirements.txt` ya incluye esta restricción.

**En macOS con restricciones de sistema:**
```bash
pip install -r requirements.txt --break-system-packages
```

3. **Abrir el notebook**
```bash
jupyter notebook teg_board_analyzer.ipynb
```

O si prefieres JupyterLab:
```bash
jupyter labtebook**
```bash
jupyter notebook teg_board_analyzer.ipynb
```

## 📖 Uso Básico

### 1️⃣ Preparación

Toma una foto de tu tablero de TEG asegurándote de:
- ✅ Buena iluminación uniforme
- ✅ Ángulo perpendicular (desde arriba)
- ✅ Sin reflejos ni sombras fuertes
- ✅ Tablero completo visible

### 2️⃣ Calibración del Tablero

**Opción A: Calibración Automática (Recomendada)** 🤖

```python
# Método 1: División en cuadrícula (simple y rápido)
regiones = calibrador_automatico('mi_tablero.jpg', metodo='grid', filas=6, columnas=8)

# Método 2: Clustering por color (avanzado)
regiones = calibrador_automatico('mi_tablero.jpg', metodo='clustering', n_regiones=30)

# Método 3: Detección de contornos
regiones = calibrador_automatico('mi_tablero.jpg', metodo='contours', n_regiones=50)

# Opción A: Con calibración automática
regiones = calibrador_automatico('tablero_teg.jpg', metodo='grid')
analyzer = TEGBoardAnalyzer('tablero_teg.jpg', paises_config=regiones)

# Opción B: Con calibración guardada
regiones = importar_regiones('mi_calibracion.json')
analyzer = TEGBoardAnalyzer('tablero_teg.jpg', paises_config=regiones)

# Opción C: Con configuración manual
analyzer = TEGBoardAnalyzer('tablero_teg.jpg')

# Analizar y visualizar
analyzer.analizar_tablero()
# Visualizar con grid para medir coordenadas
herramienta_calibracion('ruta_a_tu_foto.jpg')
# Actualiza manualmente el diccionario PAISES_TEG
```

### 3️⃣ Análisis del Tablero

```python
# Crear analizador
analyzer = TEGBoardAnalyzer('tablero_teg.jpg')

# Analizar tablero
analyzer.analizar_tablero()

# Visualizar resultados
analyzer.visualizar_resultados()

# Generar reporte
df = analyzer.generar_reporte_dataframe()
df.to_csv('reporte_teg.csv')
```

## 🔬 Cómo Funciona
🤖 Calibración automática (opcional)
    ├─ Grid: División en cuadrícula
    ├─ Clustering: K-Means por color
    └─ Contours: Detección de bordes
    ↓
🎨 Conversión a espacio HSV
    ↓
🔍 Segmentación por color
    ↓
🧹 Limpieza morfológica
    ↓
🔲 Detección de contornos
    ↓
📍 Cálculo de centroides
    ↓
🗺️ Asignación a países/regionca
    ↓
🔲 Detección de contornos
    ↓
📍 Cálculo de centroides
    ↓
🗺️ Asignación a países
    ↓
📊 GCalibración Automática**: Grid, K-Means clustering, y detección de bordes Canny
- **Segmentación HSV**: Detección robusta de colores ante cambios de iluminación
- **Morfología Matemática**: Operaciones de erosión y dilatación para eliminar ruido
- **Detección de Contornos**: Identificación de regiones conectadas (fichas)
- **Momentos de Imagen**: Cálculo de centroides para ubicación precisa
- **Machine Learning**: K-Means para clustering de regiones por color

- **Segmentación HSV**: Detección robusta de colores ante cambios de iluminación
- **Morfología Matemática**: Operaciones de erosión y dilatación para eliminar ruido
- **Detección de Contornos**: Identificación de regiones conectadas (fichas)
- **Momentos de Imagen**: Cálculo de centroides para ubicación precisa
- **Mapeo Espacial**: Asignación de coordenadas a regiones geográficas

## 📊 Ejemplos de Salida

### Reporte por País

| País | Continente | Rojo | Azul | Verde | Total |
|------|------------|------|------|-------|-------|
| Brasil | America del Sur | 5 | 0 | 2 | 7 |
| Argentina | America del Sur | 4 | 0 | 0 | 4 |
| México | America del Norte | 0 | 3 | 1 | 4 |

### Gráficos Generados

- 📊 Barras: Fichas por color
- 🥧 Torta: Distribución porcentual
- 🌎 Horizontal: Fichas por continente

## 🔧 Configuración Avanzada

### Ajustar Detección de Colores

Modifica los rangos HSV en el diccionario `COLORES_FICHAS`:

```python
COLORES_FICHAS = {
    'Rojo': {
        'lower': np.array([0, 100, 100]),    # H, S, V mínimos
        'upper': np.array([10, 255, 255])    # H, S, V máximos
    }
}
```

### Calibrar Regiones de Países

Define las coordenadas rectangulares de cada país:

```python
PAISES_TEG = {
    'Argentina': {
        'region': (100, 600, 300, 800),  # x_min, y_min, x_max, y_max
        'continente': 'America del Sur'
    }
}
```

### Ajustar Filtro de Área

En el método `detectar_fichas_por_color()`:

```p📓 teg_board_analyzer.ipynb     # Notebook principal con análisis completo
├── 📄 README.md                    # Documentación principal
├── 📄 QUICKSTART.md                # Guía de inicio rápido
├── 📄 ESTRUCTURA.md                # Descripción detallada del proyecto
├── 📄 CHANGELOG.md                 # Historial de cambios
├── 📄 requirements.txt             # Dependencias Python
├── 📄 LICENSE                      # Licencia MIT
├── 🐍 ejemplo_uso.py               # Script standalone de ejemplo
│
├── 📂 ejemplos/                    # Ejemplos de uso
│   └── README.md                   # Documentación de ejemplos
│
└── 📂 docs/                        # Documentación adicional
    ├── calibracion.md              # Guía de calibración
    └── troubleshooting.md          # Solución de problemas       # Dependencias
├── .gitignore                   # Archivos ignorados
│
├── ejemplos/                    # Imágenes de ejemplo
│   ├── tablero_ejemplo.jpg
│   └── resultado_ejemplo.png
│11+ | Procesamiento y análisis de imágenes |
| **NumPy** | 1.20-1.26 ⚠️ | Operaciones matriciales (< 2.0.0 requerido) |
| **Matplotlib** | 3.9+ | Visualización y gráficos |
| **Pandas** | 2.2+ | Análisis y reportes de datos |
| **Scikit-learn** | 1.5+ | Clustering y ML (opcional) |
| **Scikit-image** | 0.24+ | Análisis avanzado de imágenes |
| **Pillow** | 10.4+ | Carga y manipulación de imágenes |

> ⚠️ **Nota de Compatibilidad**: NumPy 2.x NO es compatible con este proyecto. Usar versiones 1.20.0 a 1.26.4.

| Li❌ Error: "module compiled using NumPy 1.x cannot be run in NumPy 2.x"

**Solución**: 
```bash
pip uninstall numpy -y
pip install "numpy>=1.20.0,<2.0.0"
```

### ❌ No detecta fichas de un color

**Solución**: 
- Ajusta rangos HSV en `COLORES_FICHAS`
- Ejecuta con `mostrar_debug=True` para ver la máscara
- Verifica iluminación de la foto

### ❌ Fichas asignadas a país incorrecto
Roadmap y Mejoras Futuras

- [ ] **v2.0**: Machine Learning para detección automática sin calibración
- [ ] **v2.1**: OCR para reconocimiento de números en fichas
- [ ] **v2.2**: Tracking temporal entre múltiples fotos de la misma partida
- [ ] **v2.3**: Detección automática de bordes y perspectiva del tablero
- [ ] **v3.0**: Aplicación web con interfaz drag-and-drop
- [ ] **v3.1**: Soporte para diferentes versiones/ediciones del juego
- [ ] **v3.2**: Análisis de cartas de territorio y objetivos
- [ ] **v3.3**: API REST para integración con otras apps
- [ ] **v4.0**: App móvil (iOS/Android) con detección en tiempo real

### 🎯 Contribuciones Buscadas

- Mejoras en algoritmos de detección
- Datasets de tableros de TEG etiquetados
- Soporte para más variantes del juego
- Traducciones y documentación
- Aumenta `self.area_minima` en la clase `TEGBoardAnalyzer`
- Mejora calidad de foto (menos sombr🎉 Si quieres mejorar este proyecto:

1. **Fork** el repositorio
2. Crea una **rama** para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. **Commit** tus cambios (`git commit -am 'Añadir nueva funcionalidad'`)
4. **Push** a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un **Pull Request**

### 📋 Guías para Contribuir

- **Código**: Sigue PEP 8 para Python
- **Commits**: Mensajes claros y descriptivos
- **Documen

- **Leo Alvarez** - *Desarrollo inicial y mantenimiento* - [@leoalvarez](https://github.com/leoalvarez)

## 🙏 Agradecimientos

- 🌟 Comunidad de **OpenCV** por la excelente documentación
- 🎲 Jugadores de **TEG** que inspiraron este proyecto
- 💻 Contribuidores que ayudan a mejorar el sistema
- 📚 Stack Overflow y la comunidad Python

## 📞 Soporte y Contacto

- 🐛 **Bugs y errores**: [Abrir issue](https://github.com/leoalvarez/teg-board-analyzer/issues)
- 💡 **Nuevas ideas**: [Discusiones](https://github.com/leoalvarez/teg-board-analyzer/discussions)
- ⭐ **¿Te gusta el proyecto?**: Dale una estrella en GitHub
- 🔀 **Quieres contribuir**: Lee la sección de contribuciones arriba

## ⭐ Stargazers
<div align="center">

**Hecho con ❤️ para los amantes del TEG**

*Versión 1.0.0 - Enero 2026*

[![GitHub stars](https://img.shields.io/github/stars/leoalvarez/teg-board-analyzer?style=social)](https://github.com/leoalvarez/teg-board-analyzer/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/leoalvarez/teg-board-analyzer?style=social)](https://github.com/leoalvarez/teg-board-analyzer/network)
[![GitHub watchers](https://img.shields.io/github/watchers/leoalvarez/teg-board-analyzer?style=social)](https://github.com/leoalvarez/teg-board-analyzer/watchers)

</div>sulta [docs/troubleshooting.md](docs/troubleshooting.md)ostrar_debug=True` para ver la máscara.

### Problema: Fichas asignadas a país incorrecto

**Solución**: Recalibra las coordenadas usando `herramienta_calibracion()`.

### Problema: Detecta ruido como fichas

**Solución**: Aumenta el umbral de área mínima en `detectar_fichas_por_color()`.

### Problema: Análisis muy lento

**Solución**: Reduce el tamaño de la imagen antes del análisis.

## 📈 Mejoras Futuras

- [ ] Machine Learning para detección sin calibración
- [ ] Reconocimiento de números en fichas (OCR)
- [ ] Tracking temporal entre fotos de la misma partida
- [ ] Detección automática de bordes del tablero
- [ ] App web con interfaz interactiva
- [ ] Soporte para diferentes versiones del juego
- [ ] Análisis de cartas de territorio

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si quieres mejorar este proyecto:

1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/mejora`)
3. Commit tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/mejora`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE` para más detalles.

## 👥 Autores

- **Leo Alvarez** - *Desarrollo inicial* - [GitHub](https://github.com/leoalvarez)

## 🙏 Agradecimientos

- Comunidad de OpenCV por la excelente documentación
- Jugadores de TEG que inspiraron este proyecto
- Contribuidores que ayudan a mejorar el sistema

## 📞 Contacto

¿Preguntas o sugerencias? Abre un [issue](https://github.com/tuusuario/teg-board-analyzer/issues) en GitHub.

---

**Hecho con ❤️ para los amantes del TEG**

*Versión 1.0 - Enero 2026*

## 🎓 Conceptos de Visión por Computadora

Este proyecto es una excelente introducción práctica a:

- ✅ Segmentación de imágenes por color
- ✅ Espacios de color (RGB, HSV)
- ✅ Morfología matemática
- ✅ Detección y análisis de contornos
- ✅ Cálculo de momentos de imagen
- ✅ Procesamiento de imágenes con OpenCV
- ✅ Análisis de datos con Pandas

Ideal para aprender visión por computadora de forma práctica y divertida.

---

### 📚 Recursos Adicionales

- [Documentación de OpenCV](https://docs.opencv.org/)
- [Tutorial de Espacios de Color](https://opencv-python-tutroals.readthedocs.io/en/latest/py_tutorials/py_imgproc/py_colorspaces/py_colorspaces.html)
- [Guía de Morfología Matemática](https://docs.opencv.org/master/d9/d61/tutorial_py_morphological_ops.html)
- [Análisis de Contornos](https://docs.opencv.org/master/dd/d49/tutorial_py_contour_features.html)
