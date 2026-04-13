"""
Módulo para generar visualizaciones de los análisis
"""

import matplotlib.pyplot as plt
import matplotlib
import pandas as pd
import os
from pathlib import Path

# Configurar matplotlib para que funcione sin GUI
matplotlib.use('Agg')

class ReportVisualizer:
    """Clase para generar gráficos y visualizaciones"""
    
    def __init__(self, output_dir='outputs/graficos'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        plt.style.use('default')
        self.colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#DDA0DD']
        
    def create_bar_chart_sales_by_branch(self, sales_by_branch):
        """
        Gráfico de barras: Ventas sin IGV por sede
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        branches = list(sales_by_branch.index)
        values = list(sales_by_branch.values)
        
        bars = ax.bar(branches, values, color=self.colors[0], edgecolor='black', linewidth=1.5)
        ax.set_xlabel('Sede', fontsize=12, fontweight='bold')
        ax.set_ylabel('Ventas sin IGV (S/)', fontsize=12, fontweight='bold')
        ax.set_title('Ventas sin IGV por Sede', fontsize=14, fontweight='bold', pad=20)
        ax.tick_params(axis='x', rotation=45)
        
        # Agregar valores en las barras
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'S/ {value:,.0f}', 
                   horizontalalignment='center',  # Cambiado de 'ha' a 'horizontalalignment'
                   verticalalignment='bottom',     # Cambiado de 'va' a 'verticalalignment'
                   fontsize=9)
        
        plt.tight_layout()
        
        filepath = self.output_dir / 'ventas_por_sede.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {filepath}")
        return str(filepath)
    
    def create_horizontal_bar_chart_top_models(self, top_models):
        """
        Gráfico de barras horizontales: Top 5 modelos más vendidos
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        models = list(top_models.index)
        counts = list(top_models.values)
        
        y_pos = range(len(models))
        bars = ax.barh(y_pos, counts, color=self.colors[1], edgecolor='black', linewidth=1.5)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(models)
        ax.set_xlabel('Número de Ventas', fontsize=12, fontweight='bold')
        ax.set_ylabel('Modelo', fontsize=12, fontweight='bold')
        ax.set_title('Top 5 Modelos de Vehículos Más Vendidos', fontsize=14, fontweight='bold', pad=20)
        ax.invert_yaxis()
        
        # Agregar valores
        for i, (model, count) in enumerate(zip(models, counts)):
            ax.text(count, i, f' {count}', 
                   verticalalignment='center',  # Cambiado de 'va' a 'verticalalignment'
                   fontsize=10, fontweight='bold')
        
        plt.tight_layout()
        
        filepath = self.output_dir / 'top_5_modelos.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {filepath}")
        return str(filepath)
    
    def create_bar_chart_top_channels(self, channels):
        """
        Gráfico de barras: Canales con más ventas
        """
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Tomar top 10 canales si hay muchos
        top_channels = channels.head(10)
        
        channels_names = list(top_channels.index)
        values = list(top_channels.values)
        
        bars = ax.bar(channels_names, values, color=self.colors[2], edgecolor='black', linewidth=1.5)
        ax.set_xlabel('Canal', fontsize=12, fontweight='bold')
        ax.set_ylabel('Ventas sin IGV (S/)', fontsize=12, fontweight='bold')
        ax.set_title('Canales con Más Ventas', fontsize=14, fontweight='bold', pad=20)
        ax.tick_params(axis='x', rotation=45)
        
        # Agregar valores
        for bar, value in zip(bars, values):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'S/ {value:,.0f}', 
                   horizontalalignment='center',  # Cambiado de 'ha' a 'horizontalalignment'
                   verticalalignment='bottom',     # Cambiado de 'va' a 'verticalalignment'
                   fontsize=8)
        
        plt.tight_layout()
        
        filepath = self.output_dir / 'canales_ventas.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {filepath}")
        return str(filepath)
    
    def create_pie_chart_customer_segment(self, segment_sales):
        """
        Gráfico circular: Segmento de clientes por ventas sin IGV
        """
        fig, ax = plt.subplots(figsize=(8, 8))
        
        segments = list(segment_sales.index)
        values = list(segment_sales.values)
        
        # Crear gráfico circular
        wedges, texts, autotexts = ax.pie(values, labels=segments, autopct='%1.1f%%',
                                          colors=self.colors, startangle=90,
                                          textprops={'fontsize': 11})
        
        # Personalizar textos
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        ax.set_title('Segmento de Clientes por Ventas sin IGV', fontsize=14, fontweight='bold', pad=20)
        
        # Agregar leyenda con valores
        legend_labels = [f'{seg}: S/ {val:,.0f}' for seg, val in zip(segments, values)]
        ax.legend(wedges, legend_labels, title="Segmentos", loc="center left", 
                 bbox_to_anchor=(1, 0, 0.5, 1))
        
        plt.tight_layout()
        
        filepath = self.output_dir / 'segmento_clientes.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {filepath}")
        return str(filepath)
    
    def create_dashboard_summary(self, dashboard_data):
        """
        Crea un dashboard resumen con todas las métricas clave
        """
        fig = plt.figure(figsize=(16, 12))
        
        # Título principal
        fig.suptitle('DASHBOARD DE VENTAS - ANÁLISIS COMPLETO', 
                    fontsize=18, fontweight='bold', y=0.98)
        
        # 1. Ventas por sede
        ax1 = plt.subplot(2, 2, 1)
        branches = list(dashboard_data['ventas_por_sede'].keys())
        values = list(dashboard_data['ventas_por_sede'].values())
        ax1.bar(branches, values, color=self.colors[0])
        ax1.set_title('Ventas sin IGV por Sede', fontsize=12, fontweight='bold')
        ax1.set_xlabel('Sede')
        ax1.set_ylabel('Ventas (S/)')
        ax1.tick_params(axis='x', rotation=45)
        
        # 2. Top 5 modelos
        ax2 = plt.subplot(2, 2, 2)
        models = list(dashboard_data['top_5_modelos'].keys())
        counts = list(dashboard_data['top_5_modelos'].values())
        y_pos = range(len(models))
        ax2.barh(y_pos, counts, color=self.colors[1])
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels(models)
        ax2.set_title('Top 5 Modelos Más Vendidos', fontsize=12, fontweight='bold')
        ax2.set_xlabel('Número de Ventas')
        ax2.invert_yaxis()
        
        # 3. Canales con más ventas
        ax3 = plt.subplot(2, 2, 3)
        channels = dict(list(dashboard_data['canales_ventas'].items())[:8])
        ax3.bar(list(channels.keys()), list(channels.values()), color=self.colors[2])
        ax3.set_title('Canales con Más Ventas', fontsize=12, fontweight='bold')
        ax3.set_xlabel('Canal')
        ax3.set_ylabel('Ventas (S/)')
        ax3.tick_params(axis='x', rotation=45)
        
        # 4. Segmento de clientes
        ax4 = plt.subplot(2, 2, 4)
        segments = list(dashboard_data['segmento_ventas'].keys())
        seg_values = list(dashboard_data['segmento_ventas'].values())
        ax4.pie(seg_values, labels=segments, autopct='%1.1f%%', colors=self.colors)
        ax4.set_title('Segmento de Clientes', fontsize=12, fontweight='bold')
        
        # Agregar métricas clave en la parte inferior
        textstr = f"📊 MÉTRICAS CLAVE\n" \
                 f"• Clientes únicos: {dashboard_data['clientes_unicos']:,}\n" \
                 f"• Total de ventas: {dashboard_data['total_ventas']:,}\n" \
                 f"• Total sin IGV: S/ {dashboard_data['totales']['total_sin_igv']:,.2f}\n" \
                 f"• Total con IGV: S/ {dashboard_data['totales']['total_con_igv']:,.2f}"
        
        plt.figtext(0.5, 0.02, textstr, ha='center', fontsize=10, 
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout()
        plt.subplots_adjust(bottom=0.1)
        
        filepath = self.output_dir / 'dashboard_resumen.png'
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Gráfico guardado: {filepath}")
        return str(filepath)