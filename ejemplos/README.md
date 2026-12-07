# Ejemplos de Uso

Esta carpeta documenta casos de uso y buenas prácticas para probar TEG Board Analyzer. La imagen de ejemplo del repositorio es `imagen3.jpeg` (en la raíz).

## Estructura

```
ejemplos/
└── README.md                    # Este archivo
```

La imagen de ejemplo incluida en el repositorio es `imagen3.jpeg`, en la raíz del proyecto.

## Casos de Uso

### 1. Probar sin tablero físico
```python
# Crear imagen sintética de prueba
crear_imagen_prueba('ejemplos/tablero_sintetico.jpg', width=1200, height=800)

# Analizar
analyzer = TEGBoardAnalyzer('ejemplos/tablero_sintetico.jpg')
analyzer.analizar_tablero()
```

### 2. Aprender calibración
```python
# Usar imagen de ejemplo para practicar
herramienta_calibracion('imagen3.jpeg')
```

### 3. Comparar resultados
Usa `imagen3.jpeg` para verificar que tu calibración funciona correctamente.

## Características de Buenas Fotos

Para obtener mejores resultados, tus fotos deben tener:

- **Iluminación uniforme** sin sombras fuertes
- **Ángulo perpendicular** (90°) desde arriba del tablero
- **Sin reflejos** ni brillos en las fichas
- **Resolución mínima** de 800x600 píxeles
- **Tablero completo** visible en el encuadre
- **Foco nítido** sin desenfoque
- **Formato JPG o PNG** sin compresión excesiva

## Cómo Tomar Fotos Óptimas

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

## Errores Comunes a Evitar

| Evitar | Hacer |
|----------|---------|
| Foto en ángulo diagonal | Foto perpendicular |
| Una sola luz lateral | Iluminación uniforme |
| Flash directo | Luz difusa |
| Tablero parcialmente visible | Tablero completo en cuadro |
| Baja resolución (< 800px) | Alta resolución (> 1080p) |
| Foto movida o borrosa | Foto nítida y enfocada |

## Agregar Tus Propios Ejemplos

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

## Ideas para armar un dataset propio

Si querés hacer análisis estadísticos, podés juntar:

- Varias fotos de la misma partida en distintos momentos
- Fotos del mismo tablero con diferentes iluminaciones
- Anotaciones manuales de posiciones de fichas (ground truth)

---

**Nota**: el repositorio solo incluye una imagen de ejemplo (`imagen3.jpeg`) para mantener el tamaño pequeño. Para más pruebas:

1. Tomá tus propias fotos siguiendo esta guía.
2. Creá imágenes sintéticas con `crear_imagen_prueba()` (definida en el notebook).

---

**¿Dudas?** Abrí un [issue](https://github.com/alvarezleonardo/teg_board_analyzer/issues) con la etiqueta `ejemplos`.
