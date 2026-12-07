# Inicio Rápido

Guía de 5 minutos para empezar a usar el Analizador de Tablero de TEG.

---

## En 3 Pasos

### 1. Instalar (1 minuto)

```bash
# Clonar repositorio
git clone https://github.com/alvarezleonardo/teg_board_analyzer.git
cd teg_board_analyzer

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Preparar Foto (1 minuto)

Toma una foto de tu tablero:
- Desde arriba (perpendicular)
- Con buena iluminación
- Tablero completo visible

Para probar sin foto propia, el repositorio incluye la imagen de ejemplo `imagen3.jpeg`. Si usás tu foto, guardala en la carpeta del proyecto (por ejemplo `mi_tablero.jpg`).

### 3. Analizar (3 minutos)

#### Opción A: Notebook (recomendado)

```bash
jupyter notebook teg_board_analyzer.ipynb
```

En el notebook:
1. Ejecuta las celdas de configuración (imports, `COLORES_FICHAS` y `PAISES_TEG`)
2. En la celda donde se define la imagen, apuntá a tu foto o a `imagen3.jpeg`
3. Ejecuta las celdas de análisis y visualización
4. Revisá los resultados

#### Opción B: Script

```bash
python ejemplo_uso.py imagen3.jpeg
```

Genera automáticamente:
- `reporte_teg.csv` - Reporte en CSV
- `reporte_teg.xlsx` - Reporte en Excel
- `resultado.png` - Visualización

---

## Primera Ejecución

### Si las fichas NO se detectan correctamente:

**1. Calibrar regiones automáticamente** (1 minuto)

```python
# En el notebook:
regiones = calibrador_automatico('imagen3.jpeg', metodo='grid', filas=6, columnas=8)
analyzer = TEGBoardAnalyzer('imagen3.jpeg', paises_config=regiones)
analyzer.analizar_tablero()
```

**2. Calibrar colores** (5 minutos)

En el notebook, ejecuta con debug:
```python
analyzer.detectar_fichas_por_color('Rojo', mostrar_debug=True)
```

Ajusta los rangos HSV de `COLORES_FICHAS` si es necesario.

**3. Calibrar regiones manualmente** (10 minutos)

Si la calibración automática no funciona bien:
```python
herramienta_calibracion('imagen3.jpeg')
```

Anota las coordenadas y actualiza `PAISES_TEG`.

---

## Resultados Esperados

Después del análisis verás:

### Consola
```
Analizando tablero de TEG...

Detectando fichas Rojo... 15 detectadas
Detectando fichas Azul... 12 detectadas
...

Análisis completo: 68 fichas totales
```

### Reporte CSV
```csv
País,Continente,Rojo,Azul,Verde,Total
Brasil,America del Sur,5,0,2,7
Argentina,America del Sur,4,0,0,4
```

### Visualización
Imagen del tablero con:
- Círculos de colores = fichas detectadas
- Rectángulos amarillos = regiones de países

---

## Comandos Útiles

### Crear imagen de prueba (sin tablero físico)
```python
# En el notebook
crear_imagen_prueba('tablero_test.jpg')
```

### Exportar solo CSV
```python
df = analyzer.generar_reporte_dataframe()
df.to_csv('mi_reporte.csv')
```

### Análisis solo de un continente
```python
# Modificar PAISES_TEG para incluir solo América del Sur
```

---

## Problemas Comunes

| Problema | Solución Rápida |
|----------|----------------|
| "No module named 'cv2'" | `pip install opencv-python-headless` |
| No detecta fichas | Ajustar rangos HSV (ver `docs/calibracion.md`) |
| Fichas en país incorrecto | Calibrar regiones (`herramienta_calibracion`) |
| Muchos falsos positivos | Aumentar área mínima en código |

**Más ayuda**: Ver `docs/troubleshooting.md`

---

## Aprender Más

- **Calibración completa**: `docs/calibracion.md`
- **Solucionar problemas**: `docs/troubleshooting.md`
- **Documentación completa**: `README.md`

---

## Tips Pro

### Mejor calidad de foto
```bash
# Reducir tamaño si es muy grande
convert imagen3.jpeg -resize 1920x1080 imagen3_optimizada.jpg
```

### Análisis rápido (solo visualización)
```python
analyzer = TEGBoardAnalyzer('imagen3.jpeg')
analyzer.analizar_tablero()
analyzer.visualizar_resultados()
# Omitir reportes y exportación
```

### Guardar configuración calibrada
```python
import json
with open('mi_calibracion.json', 'w') as f:
    json.dump(PAISES_TEG, f)
```

---

## Siguiente Nivel

Una vez que funcione básicamente:

1. **Optimizar calibración** - Ajustar para tu tablero específico
2. **Múltiples fotos** - Analizar progreso de partidas
3. **Estadísticas** - Comparar múltiples análisis
4. **Automatizar** - Integrar en tus flujos de trabajo

---

## Checklist de Inicio

- [ ] Dependencias instaladas
- [ ] Foto del tablero tomada
- [ ] Notebook ejecutado
- [ ] Resultados visualizados
- [ ] Calibración básica realizada
- [ ] Primeros reportes generados

¡Si completaste todo, ya eres un experto!

---

**¿Listo para analizar tu primera partida de TEG?**

*Tiempo total estimado: 5-15 minutos*
