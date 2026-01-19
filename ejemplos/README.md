# 📸 Ejemplos de Uso

Esta carpeta contiene imágenes de ejemplo y casos de uso para probar el sistema TEG Board Analyzer.

## 📁 Estructura

```
ejemplos/
├── README.md                    # Este archivo
├── tablero_ejemplo.jpg          # Foto ejemplo de tablero completo
├── resultado_ejemplo.png        # Visualización de resultados
├── tablero_pequeno.jpg          # Ejemplo de imagen pequeña (300x168)
└── calibracion/
    ├── america_sur.jpg          # Ejemplos por continente
    ├── europa.jpg
    └── asia.jpg
```

## 🎯 Casos de Uso

### 1️⃣ Probar sin tablero físico
```python
# Crear imagen sintética de prueba
crear_imagen_prueba('ejemplos/tablero_sintetico.jpg', width=1200, height=800)

# Analizar
analyzer = TEGBoardAnalyzer('ejemplos/tablero_sintetico.jpg')
analyzer.analizar_tablero()
```

### 2️⃣ Aprender calibración
```python
# Usar imagen de ejemplo para practicar
herramienta_calibracion('ejemplos/tablero_ejemplo.jpg')
```

### 3️⃣ Comparar resultados
Usa las imágenes de ejemplo para verificar que tu calibración funciona correctamente.

### 4️⃣ Diferentes resoluciones
- `tablero_ejemplo.jpg`: Imagen de alta resolución (1920x1080+)
- `tablero_pequeno.jpg`: Imagen pequeña (300x168) para probar auto-ajuste

## ✅ Características de Buenas Fotos

Para obtener mejores resultados, tus fotos deben tener:

- ✅ **Iluminación uniforme** sin sombras fuertes
- ✅ **Ángulo perpendicular** (90°) desde arriba del tablero
- ✅ **Sin reflejos** ni brillos en las fichas
- ✅ **Resolución mínima** de 800x600 píxeles
- ✅ **Tablero completo** visible en el encuadre
- ✅ **Foco nítido** sin desenfoque
- ✅ **Formato JPG o PNG** sin compresión excesiva

## 📸 Cómo Tomar Fotos Óptimas

### Configuración Recomendada

1. **Posición de cámara**: Centrada sobre el tablero, apuntando directamente hacia abajo
2. **Distancia**: Lo suficientemente lejos para capturar todo el tablero
3. **Iluminación**: Luz natural difusa o múltiples fuentes de luz artificial
4. **Hora**: Evitar mediodía con sol directo (crea sombras fuertes)
5. **Flash**: Desactivado (puede crear reflejos)

### Configuración de Cámara

- **Resolución**: Mínimo 1920x1080, recomendado 4K
- **Formato**: JPEG calidad alta o PNG
- **ISO**: Bajo (100-400) para reducir ruido
- **Exposición**: Automática o ligeramente sobreexpuesta

## 🚫 Errores Comunes a Evitar

| ❌ Evitar | ✅ Hacer |
|----------|---------|
| Foto en ángulo diagonal | Foto perpendicular |
| Una sola luz lateral | Iluminación uniforme |
| Flash directo | Luz difusa |
| Tablero parcialmente visible | Tablero completo en cuadro |
| Baja resolución (< 800px) | Alta resolución (> 1080p) |
| Foto movida o borrosa | Foto nítida y enfocada |

## 🔧 Agregar Tus Propios Ejemplos

Para contribuir con ejemplos al proyecto:

1. **Prepara la imagen** siguiendo las guías arriba
2. **Renombra** descriptivamente: `tablero_inicio_partida.jpg`
3. **Coloca** en la carpeta `ejemplos/`
4. **Documenta** en este README qué muestra la imagen
5. **Crea Pull Request** si quieres compartirla

### Formato de Contribución

```markdown
### Mi Ejemplo: [Nombre]
- **Archivo**: `mi_tablero.jpg`
- **Descripción**: Tablero al inicio de partida de 4 jugadores
- **Resolución**: 1920x1080
- **Características**: Buena iluminación natural, foto perpendicular
- **Uso**: Ejemplo para principiantes
```

## 📊 Datasets de Ejemplo

Si quieres entrenar modelos de ML o hacer análisis estadísticos, considera crear:

- Multiple fotos de la misma partida en diferentes momentos
- Fotos del mismo tablero con diferentes iluminaciones
- Fotos de diferentes versiones/ediciones de TEG
- Anotaciones manuales de posiciones de fichas (ground truth)

## 🎓 Ejemplos Educativos

Incluimos ejemplos que demuestran:

1. **Detección básica**: Tablero simple con pocos colores
2. **Caso complejo**: Tablero lleno con 6+ colores
3. **Mala iluminación**: Cómo NO tomar fotos
4. **Buena práctica**: Ejemplo ideal de foto
5. **Imágenes pequeñas**: Funcionamiento con baja resolución

---

**📝 Nota**: Por defecto, este repositorio NO incluye imágenes de ejemplo para mantener el tamaño pequeño. 

**Opciones**:
1. Toma tus propias fotos siguiendo esta guía
2. Crea imágenes sintéticas con `crear_imagen_prueba()`
3. Descarga ejemplos desde [Releases](https://github.com/leoalvarez/teg-board-analyzer/releases)

---

**¿Dudas?** Abre un [issue](https://github.com/leoalvarez/teg-board-analyzer/issues) con la etiqueta `ejemplos`

