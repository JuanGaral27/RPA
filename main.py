"""
Script principal para ejecutar el RPA de análisis de ventas
"""

from pathlib import Path
import os

# Importar desde la carpeta src
from src.dataloader import DataLoader
from src.analysis import SalesAnalyzer
from src.visualizations import ReportVisualizer
from src.whatsapp_sender import WhatsAppSender

def find_file(filename, search_paths):
    """Busca un archivo en múltiples rutas"""
    for search_path in search_paths:
        full_path = Path(search_path) / filename
        if full_path.exists():
            return str(full_path)
    return None

def main():
    print("="*60)
    print("🤖 RPA - ANÁLISIS DE VENTAS Y ENVÍO A WHATSAPP")
    print("="*60)
    print("Iniciando proceso automatizado...\n")
    
    # Nombre del archivo de ventas
    SALES_FILENAME = "VentasFundamentos.xlsx"
    VEHICLES_FILENAME = "Vehiculos.xlsx"
    
    # Posibles ubicaciones donde puede estar el archivo
    search_paths = [
        Path.cwd(),  # Carpeta actual (donde está main.py)
        Path.cwd() / "data",  # Carpeta data
        Path.cwd() / "Data",  # Carpeta Data (con D mayúscula)
        Path.cwd() / "datos",  # Carpeta datos
        Path.cwd().parent,  # Carpeta padre
        Path.home() / "Desktop",  # Escritorio
        Path.home() / "Downloads",  # Descargas
        Path.home() / "Documents",  # Documentos
    ]
    
    # Buscar el archivo de ventas
    SALES_FILE = find_file(SALES_FILENAME, search_paths)
    
    if SALES_FILE is None:
        print(f"❌ ERROR: No se encontró el archivo '{SALES_FILENAME}'")
        print("\n📁 Ubicaciones buscadas:")
        for path in search_paths:
            print(f"   - {path / SALES_FILENAME}")
        print("\n💡 Soluciones:")
        print("   1. Asegúrate de que el archivo existe")
        print("   2. Coloca 'Ventas Fundamentos.xlsx' en la carpeta 'data'")
        print("   3. O colócalo en la misma carpeta que main.py")
        return
    
    print(f"✅ Archivo encontrado: {SALES_FILE}")
    
    # Buscar archivo de vehículos (opcional)
    VEHICLES_FILE = find_file(VEHICLES_FILENAME, search_paths)
    if VEHICLES_FILE:
        print(f"✅ Archivo de vehículos encontrado: {VEHICLES_FILE}")
    else:
        print(f"⚠️ Archivo de vehículos no encontrado (opcional)")
    
    WHATSAPP_TO_NUMBER = "whatsapp:+1234567890"
    
    # 1. CARGAR DATOS
    print("\n📂 [1/5] Cargando datos desde Excel...")
    data_loader = DataLoader(SALES_FILE)
    
    try:
        df_ventas = data_loader.load_sales_data()
        
        if VEHICLES_FILE:
            df_ventas = data_loader.load_vehicles_data(VEHICLES_FILE)
        
        if not data_loader.validate_data():
            print("❌ Error: Los datos no tienen la estructura esperada")
            return
        
        print(f"✅ Datos cargados: {len(df_ventas)} registros")
        
    except Exception as e:
        print(f"❌ Error al cargar datos: {e}")
        return
    
    # 2. ANALIZAR DATOS
    print("\n📊 [2/5] Realizando análisis...")
    analyzer = SalesAnalyzer(df_ventas)
    
    try:
        dashboard_data = analyzer.generate_summary_dashboard()
        analyzer.print_summary()
        print("✅ Análisis completado")
        
    except Exception as e:
        print(f"❌ Error en análisis: {e}")
        return
    
    # 3. GENERAR GRÁFICOS
    print("\n📈 [3/5] Generando gráficos...")
    visualizer = ReportVisualizer(output_dir='outputs/graficos')
    
    try:
        chart_sales = visualizer.create_bar_chart_sales_by_branch(
            analyzer.results['ventas_por_sede']
        )
        
        chart_models = visualizer.create_horizontal_bar_chart_top_models(
            analyzer.results['top_5_modelos']
        )
        
        chart_channels = visualizer.create_bar_chart_top_channels(
            analyzer.results['canales_ventas']
        )
        
        chart_segment = visualizer.create_pie_chart_customer_segment(
            analyzer.results['segmento_ventas']
        )
        
        dashboard = visualizer.create_dashboard_summary(dashboard_data)
        
        image_paths = {
            'dashboard': dashboard,
            'ventas_por_sede': chart_sales,
            'top_modelos': chart_models,
            'canales': chart_channels,
            'segmento': chart_segment
        }
        
        print("✅ Gráficos generados")
        
    except Exception as e:
        print(f"❌ Error en gráficos: {e}")
        return
    
    # 4. ENVIAR REPORTE
    print("\n📱 [4/5] Enviando reporte a WhatsApp...")
    
    totals = dashboard_data['totales']
    summary_text = f"""📈 RESUMEN EJECUTIVO

💰 Ventas Totales:
• Sin IGV: S/ {totals['total_sin_igv']:,.2f}
• Con IGV: S/ {totals['total_con_igv']:,.2f}

👥 Métricas Clave:
• Clientes únicos: {dashboard_data['clientes_unicos']:,}
• Total ventas: {dashboard_data['total_ventas']:,}

🏆 Mejor Sede: {list(dashboard_data['ventas_por_sede'].keys())[0]}
🚗 Modelo más vendido: {list(dashboard_data['top_5_modelos'].keys())[0]}
"""
    
    whatsapp_sender = WhatsAppSender()
    whatsapp_sender.send_complete_report(
        to_number=WHATSAPP_TO_NUMBER,
        dashboard_data=dashboard_data,
        image_paths=image_paths,
        summary_text=summary_text
    )
    
    # 5. FINALIZAR
    print("\n🎉 [5/5] Proceso completado!")
    print("="*60)

if __name__ == "__main__":
    main()