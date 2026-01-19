# 🎯 Guía Completa de Calibración

Esta guía te llevará paso a paso por el proceso de calibración del Analizador de Tablero de TEG.

---

## ¿Por qué calibrar?

Cada tablero de TEG es ligeramente diferente:
- Dimensiones variables
- Diseño de países puede variar
- Diferentes ediciones del juego
- Ángulo y distancia de la foto

La calibración asegura que el sistema detecte correctamente en qué país está cada ficha.

---

## 📋 Preparación

### 1. Tomar la foto de referencia

Sigue estas recomendaciones para obtener la mejor foto:

✅ **Hacer:**
- Coloca el tablero sobre una superficie plana
- Fotografía desde directamente arriba (90°)
- Usa buena iluminación, uniforme y sin sombras
- Asegúrate de que todo el tablero esté visible
- Resolución mínima recomendada: 1920x1080

❌ **Evitar:**
- Fotos en ángulo
- Sombras de objetos o personas
- Reflejos o brillos intensos
- Partes del tablero cortadas
- Fotos borrosas o movidas

### 2. Preparar el entorno

```python
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Cargar tu imagen
RUTA_IMAGEN = 'mi_tablero_teg.jpg'
```

---

## 🔧 Proceso de Calibración

### Paso 1: Visualizar el tablero con coordenadas

```python
def herramienta_calibracion(image_path):
    """Muestra el tablero con grid de coordenadas"""
    img = cv2.imread(image_path)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    print(f"📏 Dimensiones de la imagen: {img_rgb.shape[1]} x {img_rgb.shape[0]} pixels")
    print(f"   (ancho x alto)")
    print("\n📍 Sistema de coordenadas:")
    print("   - Origen (0, 0): Esquina superior izquierda")
    print("   - Eje X: Aumenta hacia la derecha")
    print("   - Eje Y: Aumenta hacia abajo")
    
    plt.figure(figsize=(20, 12))
    plt.imshow(img_rgb)
    plt.title('Tablero - Pasa el mouse para ver coordenadas', fontsize=16)
    plt.grid(True, alpha=0.3, color='yellow', linewidth=0.5)
    
    # Agregar marcas cada 100 pixels
    ax = plt.gca()
    ax.set_xticks(range(0, img_rgb.shape[1], 100))
    ax.set_yticks(range(0, img_rgb.shape[0], 100))
    
    plt.tight_layout()
    plt.show()

# Ejecutar
herramienta_calibracion(RUTA_IMAGEN)
```

### Paso 2: Calibrar regiones por continente

Calibra un continente a la vez para mantener el trabajo organizado.

#### América del Sur (Ejemplo)

```python
# 1. Identifica visualmente cada país en la imagen
# 2. Anota las coordenadas de las esquinas

AMERICA_SUR = {
    'Argentina': {
        'region': (100, 600, 300, 800),  # Ajustar según tu tablero
        'continente': 'America del Sur'
    },
    'Brasil': {
        'region': (250, 500, 450, 750),
        'continente': 'America del Sur'
    },
    'Chile': {
        'region': (50, 650, 150, 850),
        'continente': 'America del Sur'
    },
    'Peru': {
        'region': (150, 500, 250, 650),
        'continente': 'America del Sur'
    },
    'Colombia': {
        'region': (150, 400, 280, 550),
        'continente': 'America del Sur'
    },
    'Uruguay': {
        'region': (280, 700, 350, 780),
        'continente': 'America del Sur'
    },
}
```

#### Consejos para definir regiones:

1. **Usa regiones rectangulares generosas**
   - Es mejor que la región sea un poco grande
   - Incluye todo el territorio del país
   - Un poco de solapamiento con países vecinos es aceptable

2. **Coordenadas: (x_min, y_min, x_max, y_max)**
   ```
   (x_min, y_min) ←─────────┐
         ↓                  │
         ↓                  │
         └─────────→ (x_max, y_max)
   ```

3. **Verifica las coordenadas**
   - `x_max` debe ser mayor que `x_min`
   - `y_max` debe ser mayor que `y_min`

### Paso 3: Validar las regiones

```python
def validar_regiones(image_path, paises_dict):
    """Dibuja las regiones para verificar que están correctas"""
    img = cv2.imread(image_path)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    fig, ax = plt.subplots(1, 1, figsize=(20, 12))
    ax.imshow(img_rgb)
    
    # Dibujar cada región
    for pais, info in paises_dict.items():
        x_min, y_min, x_max, y_max = info['region']
        
        # Rectángulo
        rect = plt.Rectangle((x_min, y_min), x_max-x_min, y_max-y_min,
                            fill=False, edgecolor='red', linewidth=2)
        ax.add_patch(rect)
        
        # Etiqueta
        ax.text((x_min+x_max)/2, (y_min+y_max)/2, pais,
               fontsize=10, ha='center', color='white',
               bbox=dict(boxstyle='round', facecolor='red', alpha=0.7))
    
    ax.set_title('Validación de Regiones', fontsize=16)
    plt.show()

# Validar América del Sur
validar_regiones(RUTA_IMAGEN, AMERICA_SUR)
```

### Paso 4: Ajustar regiones problemáticas

Si dos regiones se solapan mucho o una ficha no se detecta:

```python
def encontrar_punto_conflicto(x, y, paises_dict):
    """Verifica a qué país(es) pertenece una coordenada"""
    paises_encontrados = []
    
    for pais, info in paises_dict.items():
        x_min, y_min, x_max, y_max = info['region']
        if x_min <= x <= x_max and y_min <= y <= y_max:
            paises_encontrados.append(pais)
    
    if len(paises_encontrados) == 0:
        print(f"⚠️  ({x}, {y}) no pertenece a ningún país")
    elif len(paises_encontrados) == 1:
        print(f"✓ ({x}, {y}) → {paises_encontrados[0]}")
    else:
        print(f"⚠️  ({x}, {y}) pertenece a múltiples países: {paises_encontrados}")
        print(f"   Considera ajustar las regiones para evitar solapamiento")

# Probar una coordenada
encontrar_punto_conflicto(200, 700, AMERICA_SUR)
```

### Paso 5: Completar todos los continentes

Repite el proceso para cada continente:

```python
PAISES_TEG_CALIBRADO = {
    **AMERICA_SUR,
    **AMERICA_NORTE,
    **EUROPA,
    **AFRICA,
    **ASIA,
    **OCEANIA,
}
```

---

## 🎨 Calibración de Colores

### Paso 1: Detectar colores HSV de tus fichas

```python
def analizar_color_ficha(image_path, x, y, radio=10):
    """Analiza el color de una ficha en una posición específica"""
    img = cv2.imread(image_path)
    img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Obtener región alrededor del punto
    y_start, y_end = max(0, y-radio), min(img_hsv.shape[0], y+radio)
    x_start, x_end = max(0, x-radio), min(img_hsv.shape[1], x+radio)
    region = img_hsv[y_start:y_end, x_start:x_end]
    
    # Calcular promedio y rangos
    h_mean = np.mean(region[:,:,0])
    s_mean = np.mean(region[:,:,1])
    v_mean = np.mean(region[:,:,2])
    
    h_min, h_max = np.min(region[:,:,0]), np.max(region[:,:,0])
    s_min, s_max = np.min(region[:,:,1]), np.max(region[:,:,1])
    v_min, v_max = np.min(region[:,:,2]), np.max(region[:,:,2])
    
    print(f"📊 Análisis de color en ({x}, {y}):")
    print(f"   Promedio HSV: ({h_mean:.1f}, {s_mean:.1f}, {v_mean:.1f})")
    print(f"   Rangos:")
    print(f"     H: {h_min} - {h_max}")
    print(f"     S: {s_min} - {s_max}")
    print(f"     V: {v_min} - {v_max}")
    print(f"\n💡 Rango sugerido:")
    print(f"   'lower': np.array([{max(0, int(h_mean-15))}, {max(0, int(s_mean-50))}, {max(0, int(v_mean-50))}])")
    print(f"   'upper': np.array([{min(180, int(h_mean+15))}, 255, 255])")

# Analizar una ficha roja en tu imagen
analizar_color_ficha(RUTA_IMAGEN, 150, 700, radio=15)
```

### Paso 2: Calibrar cada color

Haz click en una ficha de cada color y anota los rangos:

```python
COLORES_CALIBRADOS = {
    'Rojo': {
        'lower': np.array([0, 100, 100]),
        'upper': np.array([10, 255, 255])
    },
    'Azul': {
        'lower': np.array([100, 100, 100]),
        'upper': np.array([130, 255, 255])
    },
    # ... continuar con cada color
}
```

### Paso 3: Validar detección de colores

```python
def validar_deteccion_color(image_path, color_nombre, color_config):
    """Prueba la detección de un color específico"""
    img = cv2.imread(image_path)
    img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Crear máscara
    mask = cv2.inRange(img_hsv, color_config['lower'], color_config['upper'])
    
    # Aplicar morfología
    kernel = np.ones((5,5), np.uint8)
    mask_clean = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_CLOSE, kernel)
    
    # Visualizar
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    axes[0].imshow(img_rgb)
    axes[0].set_title('Imagen Original')
    axes[0].axis('off')
    
    axes[1].imshow(mask, cmap='gray')
    axes[1].set_title(f'Máscara {color_nombre} (Raw)')
    axes[1].axis('off')
    
    axes[2].imshow(mask_clean, cmap='gray')
    axes[2].set_title(f'Máscara {color_nombre} (Limpia)')
    axes[2].axis('off')
    
    plt.tight_layout()
    plt.show()
    
    # Contar pixels detectados
    pixels_detectados = np.sum(mask_clean > 0)
    print(f"Pixels detectados para {color_nombre}: {pixels_detectados}")

# Validar color rojo
validar_deteccion_color(RUTA_IMAGEN, 'Rojo', COLORES_CALIBRADOS['Rojo'])
```

---

## ✅ Checklist de Calibración

Usa esta lista para asegurarte de que todo está calibrado:

- [ ] Foto de buena calidad (perpendicular, bien iluminada)
- [ ] Dimensiones de la imagen conocidas
- [ ] Todos los países tienen regiones definidas
- [ ] Regiones validadas visualmente (sin solapamientos críticos)
- [ ] Prueba de asignación de puntos exitosa
- [ ] Colores de fichas analizados
- [ ] Rangos HSV calibrados para cada color
- [ ] Validación de detección de colores exitosa
- [ ] Prueba completa con `mostrar_debug=True` para cada color
- [ ] Análisis completo ejecutado sin errores

---

## 💾 Guardar Configuración

Guarda tu calibración para futuro uso:

```python
import json

# Convertir arrays de NumPy a listas para JSON
config_guardable = {}
for color, ranges in COLORES_CALIBRADOS.items():
    config_guardable[color] = {
        'lower': ranges['lower'].tolist(),
        'upper': ranges['upper'].tolist()
    }

# Guardar
with open('calibracion_colores.json', 'w') as f:
    json.dump(config_guardable, f, indent=2)

with open('calibracion_paises.json', 'w') as f:
    json.dump(PAISES_TEG_CALIBRADO, f, indent=2)

print("✓ Calibración guardada")
```

### Cargar configuración guardada

```python
import json
import numpy as np

# Cargar colores
with open('calibracion_colores.json', 'r') as f:
    colores_dict = json.load(f)

COLORES_FICHAS = {}
for color, ranges in colores_dict.items():
    COLORES_FICHAS[color] = {
        'lower': np.array(ranges['lower']),
        'upper': np.array(ranges['upper'])
    }

# Cargar países
with open('calibracion_paises.json', 'r') as f:
    PAISES_TEG = json.load(f)

print("✓ Calibración cargada")
```

---

## 🎯 Calibración Rápida vs. Precisa

### Calibración Rápida (15-30 minutos)
- Calibra solo los países visibles en tu foto
- Usa rangos HSV por defecto
- Ajusta solo si hay problemas obvios

### Calibración Precisa (1-2 horas)
- Calibra todos los 50 países
- Analiza HSV de cada color de ficha
- Valida cada región y color individualmente
- Guarda múltiples configuraciones para diferentes iluminaciones

**Recomendación**: Empieza con calibración rápida y mejora según necesidad.

---

## 📞 Ayuda Adicional

Si tienes problemas durante la calibración:

1. Consulta [troubleshooting.md](troubleshooting.md)
2. Verifica que OpenCV está correctamente instalado
3. Prueba con una imagen de menor resolución primero
4. Abre un issue en GitHub con tu problema específico

---

**¡Buena calibración!** 🎯
