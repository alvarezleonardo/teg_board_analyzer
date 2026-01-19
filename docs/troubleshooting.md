# 🔧 Guía de Solución de Problemas

Esta guía te ayudará a resolver los problemas más comunes al usar el Analizador de Tablero de TEG.

---

## 🎨 Problemas con Detección de Colores

### ❌ No detecta fichas de un color específico

**Síntomas:**
- El análisis muestra 0 fichas para un color
- En el modo debug, la máscara aparece completamente negra

**Causas posibles:**
1. Rangos HSV incorrectos
2. Iluminación muy diferente a la esperada
3. Color de fichas diferente al estándar

**Soluciones:**

#### Opción 1: Calibrar rangos HSV manualmente

```python
# 1. Ejecutar detección con debug
analyzer.detectar_fichas_por_color('Rojo', mostrar_debug=True)

# 2. Ajustar rangos en COLORES_FICHAS
COLORES_FICHAS = {
    'Rojo': {
        'lower': np.array([0, 80, 80]),     # Reducir S y V para más tolerancia
        'upper': np.array([15, 255, 255])   # Aumentar H para más rango
    }
}
```

#### Opción 2: Usar herramienta de color picker

```python
def obtener_hsv_de_pixel(image_path, x, y):
    """Obtiene el valor HSV de un pixel específico"""
    img = cv2.imread(image_path)
    img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hsv = img_hsv[y, x]
    print(f"HSV en ({x}, {y}): H={hsv[0]}, S={hsv[1]}, V={hsv[2]}")
    return hsv

# Usar en una ficha roja real
obtener_hsv_de_pixel('tablero.jpg', 150, 200)
```

---

## 📍 Problemas con Ubicación de Fichas

### ❌ Fichas asignadas al país incorrecto

**Síntomas:**
- Fichas aparecen en "Desconocido"
- Fichas se asignan a países vecinos

**Causas posibles:**
1. Regiones mal calibradas
2. Foto tomada en ángulo
3. Coordenadas incorrectas

**Soluciones:**

#### Recalibrar regiones

```python
# 1. Usar herramienta de calibración
herramienta_calibracion('tablero.jpg')

# 2. Anotar coordenadas de cada país

# 3. Actualizar PAISES_TEG
PAISES_TEG = {
    'Argentina': {
        'region': (120, 620, 320, 820),  # ← Usar coordenadas exactas
        'continente': 'America del Sur'
    }
}
```

#### Verificar asignación manualmente

```python
# Probar una coordenada específica
pais = analyzer.asignar_pais(150, 700)
print(f"Coordenada (150, 700) → {pais}")
```

---

## 🔍 Problemas con Ruido y Falsos Positivos

### ❌ Detecta muchos puntos pequeños como fichas

**Síntomas:**
- Cientos de fichas detectadas
- Puntos pequeños marcados como fichas
- Ruido de la imagen detectado

**Soluciones:**

#### Aumentar área mínima

```python
# En el método detectar_fichas_por_color, línea ~80
if area > 200:  # ← Aumentar de 100 a 200 o más
```

#### Mejorar limpieza morfológica

```python
# Usar kernel más grande
kernel = np.ones((7,7), np.uint8)  # ← De (5,5) a (7,7)
mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
```

---

## 📷 Problemas con la Imagen

### ❌ Error al cargar la imagen

**Síntomas:**
```
ValueError: No se pudo cargar la imagen: tablero.jpg
```

**Soluciones:**

1. **Verificar ruta del archivo**
```python
import os
print(os.path.exists('tablero.jpg'))  # Debe ser True
print(os.path.abspath('tablero.jpg'))  # Ver ruta completa
```

2. **Usar ruta absoluta**
```python
RUTA_IMAGEN = '/Users/tuusuario/Downloads/tablero.jpg'
```

3. **Verificar formato**
- Formatos soportados: JPG, PNG, BMP
- No soporta: HEIC (iPhone), WebP

---

## ⚡ Problemas de Rendimiento

### ❌ Análisis muy lento

**Síntomas:**
- Tarda más de 30 segundos en analizar
- Memoria se agota

**Soluciones:**

#### Reducir tamaño de imagen

```python
def reducir_imagen(image_path, max_width=1920):
    """Reduce el tamaño de la imagen manteniendo proporción"""
    img = cv2.imread(image_path)
    height, width = img.shape[:2]
    
    if width > max_width:
        ratio = max_width / width
        new_height = int(height * ratio)
        img_resized = cv2.resize(img, (max_width, new_height))
        cv2.imwrite('tablero_reducido.jpg', img_resized)
        return 'tablero_reducido.jpg'
    
    return image_path

# Usar antes del análisis
ruta_optimizada = reducir_imagen('tablero_grande.jpg')
analyzer = TEGBoardAnalyzer(ruta_optimizada)
```

---

## 🌈 Problemas con Iluminación

### ❌ Detección inconsistente por iluminación

**Síntomas:**
- Funciona en algunas fotos pero no en otras
- Solo detecta en zonas bien iluminadas

**Soluciones:**

#### Normalizar iluminación

```python
def normalizar_iluminacion(image_path):
    """Mejora el contraste y balance de blancos"""
    img = cv2.imread(image_path)
    
    # Convertir a LAB
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    
    # Aplicar CLAHE (Contrast Limited Adaptive Histogram Equalization)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    l = clahe.apply(l)
    
    # Recombinar
    lab = cv2.merge([l, a, b])
    img_mejorada = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    
    cv2.imwrite('tablero_normalizado.jpg', img_mejorada)
    return 'tablero_normalizado.jpg'

# Usar antes del análisis
ruta_mejorada = normalizar_iluminacion('tablero.jpg')
```

#### Mejores prácticas para fotografiar

✅ **Hacer:**
- Iluminación uniforme desde arriba
- Foto perpendicular al tablero
- Evitar sombras de manos/objetos
- Usar flash difuso si es necesario
- Tomar foto en modo HDR

❌ **Evitar:**
- Luz directa que genera reflejos
- Sombras fuertes
- Foto en ángulo
- Fondos con colores similares

---

## 🐛 Errores Comunes de Código

### Error: `module 'cv2' has no attribute 'imread'`

**Solución:**
```bash
pip uninstall opencv-python opencv-python-headless
pip install opencv-python-headless
```

### Error: `No module named 'cv2'`

**Solución:**
```bash
pip install opencv-python-headless
```

### Error: `display is not defined`

**Solución:**
```python
# En Jupyter Notebook, usar:
from IPython.display import display
display(df)

# O simplemente:
print(df)
```

---

## 📊 Problemas con Reportes

### ❌ No se genera el archivo Excel

**Síntomas:**
```
! Para exportar a Excel instala: pip install openpyxl
```

**Solución:**
```bash
pip install openpyxl
```

### ❌ Caracteres raros en el CSV

**Solución:**
```python
# Usar encoding UTF-8
df.to_csv('reporte_teg.csv', index=False, encoding='utf-8-sig')
```

---

## 🔄 Workflow de Debugging Recomendado

### Proceso paso a paso:

1. **Verificar carga de imagen**
```python
import cv2
img = cv2.imread('tablero.jpg')
print(f"Imagen cargada: {img is not None}")
print(f"Dimensiones: {img.shape if img is not None else 'N/A'}")
```

2. **Probar un solo color con debug**
```python
analyzer = TEGBoardAnalyzer('tablero.jpg')
fichas = analyzer.detectar_fichas_por_color('Rojo', mostrar_debug=True)
print(f"Fichas rojas: {len(fichas)}")
```

3. **Verificar regiones**
```python
analyzer.visualizar_resultados(mostrar_regiones=True)
```

4. **Análisis completo**
```python
analyzer.analizar_tablero(mostrar_debug=False)
analyzer.generar_resumen()
```

---

## 💡 Tips Avanzados

### Calibración automática de colores

```python
def calibrar_color_interactivo(image_path):
    """Permite seleccionar una ficha y obtener su rango HSV"""
    img = cv2.imread(image_path)
    img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Definir callback para click
    def mouse_callback(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            hsv = img_hsv[y, x]
            print(f"\nHSV en ({x}, {y}): {hsv}")
            print(f"Rango sugerido:")
            print(f"  'lower': np.array([{max(0, hsv[0]-10)}, {max(0, hsv[1]-50)}, {max(0, hsv[2]-50)}])")
            print(f"  'upper': np.array([{min(180, hsv[0]+10)}, 255, 255])")
    
    cv2.namedWindow('Selecciona una ficha')
    cv2.setMouseCallback('Selecciona una ficha', mouse_callback)
    
    while True:
        cv2.imshow('Selecciona una ficha', img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cv2.destroyAllWindows()
```

---

## 📞 ¿Aún tienes problemas?

Si ninguna de estas soluciones funciona:

1. **Verifica las versiones**
```bash
python --version  # Debe ser 3.8+
pip list | grep opencv
pip list | grep numpy
```

2. **Crea un issue en GitHub** con:
   - Descripción del problema
   - Mensaje de error completo
   - Versión de Python y librerías
   - Código que genera el error
   - Ejemplo de imagen (si es posible)

3. **Consulta la documentación oficial**
   - [OpenCV Docs](https://docs.opencv.org/)
   - [NumPy Docs](https://numpy.org/doc/)
   - [Matplotlib Docs](https://matplotlib.org/)

---

**¡Buena suerte con tu análisis de TEG!** 🎲
