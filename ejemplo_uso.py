#!/usr/bin/env python3
"""
Script de ejemplo para usar el Analizador de Tablero de TEG

Este script demuestra cómo usar las clases del notebook en un script
Python standalone.

Uso:
    python ejemplo_uso.py ruta/a/tablero.jpg
"""

import sys
import cv2
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from collections import defaultdict
import pandas as pd

# ============================================================================
# CONFIGURACIÓN
# ============================================================================

# Definición de países (ajustar según tu tablero)
PAISES_TEG = {
    # América del Sur
    'Argentina': {'region': (100, 600, 300, 800), 'continente': 'America del Sur'},
    'Brasil': {'region': (250, 500, 450, 750), 'continente': 'America del Sur'},
    'Chile': {'region': (50, 650, 150, 850), 'continente': 'America del Sur'},
    'Peru': {'region': (150, 500, 250, 650), 'continente': 'America del Sur'},
    'Colombia': {'region': (150, 400, 280, 550), 'continente': 'America del Sur'},
    'Uruguay': {'region': (280, 700, 350, 780), 'continente': 'America del Sur'},
    
    # Agregar más países según necesites...
}

# Colores de fichas en HSV
COLORES_FICHAS = {
    'Rojo': {'lower': np.array([0, 100, 100]), 'upper': np.array([10, 255, 255])},
    'Azul': {'lower': np.array([100, 100, 100]), 'upper': np.array([130, 255, 255])},
    'Verde': {'lower': np.array([40, 100, 100]), 'upper': np.array([80, 255, 255])},
    'Amarillo': {'lower': np.array([20, 100, 100]), 'upper': np.array([40, 255, 255])},
    'Negro': {'lower': np.array([0, 0, 0]), 'upper': np.array([180, 255, 50])},
    'Rosa': {'lower': np.array([140, 100, 100]), 'upper': np.array([170, 255, 255])},
}

# ============================================================================
# CLASE PRINCIPAL
# ============================================================================

class TEGBoardAnalyzer:
    """Analizador de tablero de TEG usando visión por computadora"""
    
    def __init__(self, image_path, paises_config=PAISES_TEG, colores_config=COLORES_FICHAS):
        self.image_path = image_path
        self.paises = paises_config
        self.colores = colores_config
        
        # Cargar imagen
        self.image = cv2.imread(image_path)
        if self.image is None:
            raise ValueError(f"No se pudo cargar la imagen: {image_path}")
        
        self.image_rgb = cv2.cvtColor(self.image, cv2.COLOR_BGR2RGB)
        self.image_hsv = cv2.cvtColor(self.image, cv2.COLOR_BGR2HSV)
        
        # Resultados
        self.fichas_detectadas = []
        self.reporte = defaultdict(lambda: defaultdict(int))
    
    def detectar_fichas_por_color(self, color_nombre):
        """Detecta fichas de un color específico"""
        color_info = self.colores[color_nombre]
        
        # Crear máscara de color
        mask = cv2.inRange(self.image_hsv, color_info['lower'], color_info['upper'])
        
        # Limpieza morfológica
        kernel = np.ones((5,5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Detectar contornos
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        fichas = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 100:  # Filtrar por área mínima
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    fichas.append({
                        'color': color_nombre,
                        'x': cx,
                        'y': cy,
                        'area': area
                    })
        
        return fichas
    
    def asignar_pais(self, x, y):
        """Determina en qué país se encuentra una coordenada"""
        for pais, info in self.paises.items():
            x_min, y_min, x_max, y_max = info['region']
            if x_min <= x <= x_max and y_min <= y <= y_max:
                return pais
        return 'Desconocido'
    
    def analizar_tablero(self):
        """Analiza el tablero completo"""
        print("🎲 Analizando tablero de TEG...\n")
        
        for color_nombre in self.colores.keys():
            print(f"🔍 Detectando fichas {color_nombre}...", end=" ")
            fichas = self.detectar_fichas_por_color(color_nombre)
            
            for ficha in fichas:
                pais = self.asignar_pais(ficha['x'], ficha['y'])
                ficha['pais'] = pais
                self.fichas_detectadas.append(ficha)
                self.reporte[pais][color_nombre] += 1
            
            print(f"✓ {len(fichas)} detectadas")
        
        print(f"\n✅ Análisis completo: {len(self.fichas_detectadas)} fichas totales\n")
    
    def generar_reporte_dataframe(self):
        """Genera un DataFrame con el reporte"""
        data = []
        for pais, colores in self.reporte.items():
            row = {'País': pais, 'Continente': self.paises.get(pais, {}).get('continente', 'Desconocido')}
            row.update(colores)
            row['Total'] = sum(colores.values())
            data.append(row)
        
        df = pd.DataFrame(data)
        df = df.fillna(0)
        df = df.sort_values('Total', ascending=False)
        
        return df
    
    def exportar_resultados(self, csv_path='reporte_teg.csv', excel_path='reporte_teg.xlsx'):
        """Exporta resultados a archivos"""
        df = self.generar_reporte_dataframe()
        
        # CSV
        df.to_csv(csv_path, index=False)
        print(f"✓ Reporte CSV guardado: {csv_path}")
        
        # Excel
        try:
            df.to_excel(excel_path, index=False)
            print(f"✓ Reporte Excel guardado: {excel_path}")
        except Exception as e:
            print(f"⚠️  No se pudo guardar Excel: {e}")
    
    def visualizar_resultados(self, output_path='resultado.png'):
        """Genera visualización y la guarda"""
        fig, ax = plt.subplots(1, 1, figsize=(20, 12))
        ax.imshow(self.image_rgb)
        
        # Dibujar regiones de países
        for pais, info in self.paises.items():
            x_min, y_min, x_max, y_max = info['region']
            rect = plt.Rectangle((x_min, y_min), x_max-x_min, y_max-y_min,
                                fill=False, edgecolor='yellow', linewidth=1, alpha=0.5)
            ax.add_patch(rect)
        
        # Dibujar fichas
        colores_rgb = {
            'Rojo': 'red', 'Azul': 'blue', 'Verde': 'green',
            'Amarillo': 'yellow', 'Negro': 'black', 'Rosa': 'pink'
        }
        
        for ficha in self.fichas_detectadas:
            color = colores_rgb.get(ficha['color'], 'white')
            circle = Circle((ficha['x'], ficha['y']), 8, color=color, alpha=0.7)
            ax.add_patch(circle)
        
        ax.set_title('Análisis del Tablero de TEG', fontsize=16)
        ax.axis('off')
        
        plt.savefig(output_path, dpi=150, bbox_inches='tight')
        print(f"✓ Visualización guardada: {output_path}")
        plt.close()
    
    def generar_resumen(self):
        """Imprime resumen estadístico"""
        print("\n" + "="*60)
        print("📊 RESUMEN DEL ANÁLISIS")
        print("="*60 + "\n")
        
        # Fichas por color
        fichas_por_color = defaultdict(int)
        for ficha in self.fichas_detectadas:
            fichas_por_color[ficha['color']] += 1
        
        print("FICHAS POR COLOR:")
        for color, cantidad in sorted(fichas_por_color.items()):
            print(f"  {color:12s}: {cantidad:3d}")
        print(f"\n  {'TOTAL':12s}: {len(self.fichas_detectadas):3d}")
        
        # Países ocupados
        paises_ocupados = len([p for p in self.reporte.keys() if p != 'Desconocido'])
        print(f"\nPAÍSES OCUPADOS: {paises_ocupados}/{len(self.paises)}")
        
        print("\n" + "="*60)

# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal del script"""
    
    # Verificar argumentos
    if len(sys.argv) < 2:
        print("❌ Error: Se requiere la ruta de la imagen")
        print("\nUso:")
        print("  python ejemplo_uso.py ruta/a/tablero.jpg")
        print("\nEjemplo:")
        print("  python ejemplo_uso.py tablero_teg.jpg")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    try:
        # Crear analizador
        print(f"📸 Cargando imagen: {image_path}\n")
        analyzer = TEGBoardAnalyzer(image_path)
        
        # Analizar tablero
        analyzer.analizar_tablero()
        
        # Generar resumen
        analyzer.generar_resumen()
        
        # Exportar resultados
        print("\n💾 Exportando resultados...")
        analyzer.exportar_resultados()
        
        # Visualizar
        print("\n🎨 Generando visualización...")
        analyzer.visualizar_resultados()
        
        print("\n✅ ¡Análisis completado exitosamente!")
        
    except Exception as e:
        print(f"\n❌ Error durante el análisis: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()
