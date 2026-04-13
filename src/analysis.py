"""
Módulo para análisis financiero y estadístico de ventas
"""

import pandas as pd
import numpy as np

class SalesAnalyzer:
    """Clase para realizar análisis de ventas"""
    
    def __init__(self, df):
        self.df = df
        self.results = {}
        
    def calculate_sales_without_tax_by_branch(self):
        sales_by_branch = self.df.groupby('Sede')['Precio Venta sin IGV'].sum().sort_values(ascending=False)
        self.results['ventas_por_sede'] = sales_by_branch
        return sales_by_branch
    
    def get_top_5_models(self):
        if 'MODELO' in self.df.columns:
            top_models = self.df['MODELO'].value_counts().head(5)
        else:
            top_models = self.df['ID_Vehículo'].value_counts().head(5)
        self.results['top_5_modelos'] = top_models
        return top_models
    
    def get_top_channels(self):
        channels = self.df.groupby('Canal')['Precio Venta sin IGV'].sum().sort_values(ascending=False)
        self.results['canales_ventas'] = channels
        return channels
    
    def get_customer_segment_by_sales(self):
        segment_sales = self.df.groupby('Segmento')['Precio Venta sin IGV'].sum()
        self.results['segmento_ventas'] = segment_sales
        return segment_sales
    
    def get_unique_customers_count(self):
        unique_customers = self.df['Cliente'].nunique()
        self.results['clientes_unicos'] = unique_customers
        return unique_customers
    
    def get_total_sales_count(self):
        total_sales = len(self.df)
        self.results['total_ventas'] = total_sales
        return total_sales
    
    def calculate_total_sales(self):
        total_sin_igv = self.df['Precio Venta sin IGV'].sum()
        
        if 'Precio Venta Real' in self.df.columns:
            total_con_igv = self.df['Precio Venta Real'].sum()
        else:
            if 'IGV' in self.df.columns:
                total_con_igv = (self.df['Precio Venta sin IGV'] * (1 + self.df['IGV'])).sum()
            else:
                total_con_igv = total_sin_igv * 1.18
        
        totals = {
            'total_sin_igv': total_sin_igv,
            'total_con_igv': total_con_igv
        }
        
        self.results['totales'] = totals
        return totals
    
    def generate_summary_dashboard(self):
        self.calculate_sales_without_tax_by_branch()
        self.get_top_5_models()
        self.get_top_channels()
        self.get_customer_segment_by_sales()
        self.get_unique_customers_count()
        self.get_total_sales_count()
        self.calculate_total_sales()
        
        dashboard = {
            'ventas_por_sede': self.results['ventas_por_sede'].to_dict(),
            'top_5_modelos': self.results['top_5_modelos'].to_dict(),
            'canales_ventas': self.results['canales_ventas'].to_dict(),
            'segmento_ventas': self.results['segmento_ventas'].to_dict(),
            'clientes_unicos': self.results['clientes_unicos'],
            'total_ventas': self.results['total_ventas'],
            'totales': self.results['totales']
        }
        
        return dashboard
    
    def print_summary(self):
        print("\n" + "="*60)
        print("RESUMEN DE ANÁLISIS DE VENTAS")
        print("="*60)
        
        totals = self.results.get('totales', {})
        print(f"\n💰 TOTALES:")
        print(f"   Ventas sin IGV: S/ {totals.get('total_sin_igv', 0):,.2f}")
        print(f"   Ventas con IGV:  S/ {totals.get('total_con_igv', 0):,.2f}")
        
        print(f"\n📊 MÉTRICAS GENERALES:")
        print(f"   Clientes únicos: {self.results.get('clientes_unicos', 0):,}")
        print(f"   Total de ventas: {self.results.get('total_ventas', 0):,}")
        
        print(f"\n🏢 VENTAS POR SEDE (sin IGV):")
        for sede, monto in self.results.get('ventas_por_sede', {}).items():
            print(f"   {sede}: S/ {monto:,.2f}")
        
        print(f"\n🚗 TOP 5 MODELOS MÁS VENDIDOS:")
        for i, (modelo, cantidad) in enumerate(self.results.get('top_5_modelos', {}).items(), 1):
            print(f"   {i}. {modelo}: {cantidad} unidades")
        
        print("="*60 + "\n")