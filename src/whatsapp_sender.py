"""
Módulo para envío de reportes por WhatsApp - Genera links para compartir
"""

import os
from pathlib import Path
import webbrowser
from datetime import datetime

class WhatsAppSender:
    """Clase que genera reportes y links para compartir en WhatsApp"""
    
    def __init__(self, account_sid=None, auth_token=None, from_number=None):
        print("📱 WhatsApp Sender inicializado")
        print("   Modo: Generación de links para copiar y pegar")
    
    def generate_report_html(self, dashboard_data, image_paths, summary_text):
        """
        Genera un archivo HTML con el reporte completo
        
        Returns:
            str: Ruta del archivo HTML generado
        """
        # Crear carpeta para reportes
        report_dir = Path("outputs/reportes")
        report_dir.mkdir(parents=True, exist_ok=True)
        
        # Obtener la ruta absoluta del proyecto
        project_root = Path.cwd().absolute()
        
        # Nombre del archivo con timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        html_file = report_dir / f"reporte_ventas_{timestamp}.html"
        
        # Convertir rutas de imágenes a absolutas (para que funcionen en el navegador)
        def get_absolute_path(relative_path):
            if relative_path and Path(relative_path).exists():
                return str(Path(relative_path).absolute())
            return ""
        
        dashboard_img = get_absolute_path(image_paths.get('dashboard', ''))
        ventas_img = get_absolute_path(image_paths.get('ventas_por_sede', ''))
        modelos_img = get_absolute_path(image_paths.get('top_modelos', ''))
        canales_img = get_absolute_path(image_paths.get('canales', ''))
        segmento_img = get_absolute_path(image_paths.get('segmento', ''))
        
        # También guardar una copia de las imágenes en la carpeta de reportes
        images_report_dir = report_dir / "imagenes"
        images_report_dir.mkdir(parents=True, exist_ok=True)
        
        # Copiar imágenes a la carpeta de reportes
        copied_images = {}
        for name, img_path in [('dashboard', dashboard_img), ('ventas', ventas_img), 
                                ('modelos', modelos_img), ('canales', canales_img), 
                                ('segmento', segmento_img)]:
            if img_path and Path(img_path).exists():
                dest = images_report_dir / f"{name}.png"
                import shutil
                shutil.copy2(img_path, dest)
                copied_images[name] = f"imagenes/{name}.png"
            else:
                copied_images[name] = ""
        
        # Crear contenido HTML
        html_content = f'''<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Reporte de Ventas - RPA</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            font-size: 2em;
            margin-bottom: 10px;
        }}
        .header p {{
            opacity: 0.9;
        }}
        .metrics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }}
        .metric-card {{
            background: white;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .metric-card h3 {{
            color: #667eea;
            margin-bottom: 10px;
            font-size: 0.9em;
            text-transform: uppercase;
        }}
        .metric-card .value {{
            font-size: 2em;
            font-weight: bold;
            color: #333;
        }}
        .metric-card .currency {{
            font-size: 0.6em;
            color: #666;
        }}
        .charts {{
            padding: 30px;
        }}
        .chart-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 30px;
            margin-top: 20px;
        }}
        .chart-card {{
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .chart-card h3 {{
            background: #f8f9fa;
            padding: 15px;
            color: #667eea;
            border-bottom: 2px solid #667eea;
        }}
        .chart-card img {{
            width: 100%;
            height: auto;
            display: block;
        }}
        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 0.8em;
        }}
        .copy-link {{
            background: #28a745;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            margin: 10px;
            font-size: 1em;
        }}
        .copy-link:hover {{
            background: #218838;
        }}
        .link-box {{
            background: #e9ecef;
            padding: 10px;
            border-radius: 5px;
            margin: 10px 0;
            word-break: break-all;
            font-family: monospace;
        }}
        .error-img {{
            background: #f8d7da;
            color: #721c24;
            padding: 20px;
            text-align: center;
            border: 1px solid #f5c6cb;
        }}
        @media (max-width: 768px) {{
            .chart-grid {{
                grid-template-columns: 1fr;
            }}
            .metric-card .value {{
                font-size: 1.5em;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 REPORTE DE VENTAS - RPA</h1>
            <p>Generado automáticamente por Robotic Process Automation</p>
            <p>Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</p>
        </div>
        
        <div class="metrics">
            <div class="metric-card">
                <h3>💰 Ventas sin IGV</h3>
                <div class="value">S/ {dashboard_data['totales']['total_sin_igv']:,.2f}</div>
            </div>
            <div class="metric-card">
                <h3>💵 Ventas con IGV</h3>
                <div class="value">S/ {dashboard_data['totales']['total_con_igv']:,.2f}</div>
            </div>
            <div class="metric-card">
                <h3>👥 Clientes Únicos</h3>
                <div class="value">{dashboard_data['clientes_unicos']:,}</div>
            </div>
            <div class="metric-card">
                <h3>📦 Total Ventas</h3>
                <div class="value">{dashboard_data['total_ventas']:,}</div>
            </div>
        </div>
        
        <div class="charts">
            <h2 style="text-align: center; color: #667eea;">📈 Visualizaciones</h2>
            <div class="chart-grid">
                <div class="chart-card">
                    <h3>🏢 Ventas por Sede</h3>
                    <img src="{copied_images.get('ventas', '')}" alt="Ventas por sede" onerror="this.src='data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20400%20200%22%3E%3Crect%20width%3D%22400%22%20height%3D%22200%22%20fill%3D%22%23f8d7da%22%2F%3E%3Ctext%20x%3D%2250%25%22%20y%3D%2250%25%22%20text-anchor%3D%22middle%22%20fill%3D%22%23721c24%22%3EImagen%20no%20disponible%3C%2Ftext%3E%3C%2Fsvg%3E'">
                </div>
                <div class="chart-card">
                    <h3>🚗 Top 5 Modelos</h3>
                    <img src="{copied_images.get('modelos', '')}" alt="Top 5 modelos" onerror="this.src='data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20400%20200%22%3E%3Crect%20width%3D%22400%22%20height%3D%22200%22%20fill%3D%22%23f8d7da%22%2F%3E%3Ctext%20x%3D%2250%25%22%20y%3D%2250%25%22%20text-anchor%3D%22middle%22%20fill%3D%22%23721c24%22%3EImagen%20no%20disponible%3C%2Ftext%3E%3C%2Fsvg%3E'">
                </div>
                <div class="chart-card">
                    <h3>📢 Canales con más Ventas</h3>
                    <img src="{copied_images.get('canales', '')}" alt="Canales de venta" onerror="this.src='data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20400%20200%22%3E%3Crect%20width%3D%22400%22%20height%3D%22200%22%20fill%3D%22%23f8d7da%22%2F%3E%3Ctext%20x%3D%2250%25%22%20y%3D%2250%25%22%20text-anchor%3D%22middle%22%20fill%3D%22%23721c24%22%3EImagen%20no%20disponible%3C%2Ftext%3E%3C%2Fsvg%3E'">
                </div>
                <div class="chart-card">
                    <h3>👥 Segmento de Clientes</h3>
                    <img src="{copied_images.get('segmento', '')}" alt="Segmento de clientes" onerror="this.src='data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20400%20200%22%3E%3Crect%20width%3D%22400%22%20height%3D%22200%22%20fill%3D%22%23f8d7da%22%2F%3E%3Ctext%20x%3D%2250%25%22%20y%3D%2250%25%22%20text-anchor%3D%22middle%22%20fill%3D%22%23721c24%22%3EImagen%20no%20disponible%3C%2Ftext%3E%3C%2Fsvg%3E'">
                </div>
                <div class="chart-card">
                    <h3>📊 Dashboard Resumen</h3>
                    <img src="{copied_images.get('dashboard', '')}" alt="Dashboard" onerror="this.src='data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20400%20200%22%3E%3Crect%20width%3D%22400%22%20height%3D%22200%22%20fill%3D%22%23f8d7da%22%2F%3E%3Ctext%20x%3D%2250%25%22%20y%3D%2250%25%22%20text-anchor%3D%22middle%22%20fill%3D%22%23721c24%22%3EImagen%20no%20disponible%3C%2Ftext%3E%3C%2Fsvg%3E'">
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p>🤖 Reporte generado automáticamente por RPA con Python</p>
            <p>Universidad Rafael Urdaneta - Inteligencia Artificial</p>
            <p>Autor: Eli Mora</p>
        </div>
    </div>
    
    <div style="text-align: center; margin: 20px;">
        <button class="copy-link" onclick="copyToClipboard()">📋 Copiar enlace para WhatsApp</button>
        <div id="linkBox" class="link-box" style="max-width: 600px; margin: 10px auto;">
            file:///{html_file.absolute()}
        </div>
    </div>
    
    <script>
        function copyToClipboard() {{
            const linkBox = document.getElementById('linkBox');
            const text = linkBox.innerText;
            navigator.clipboard.writeText(text).then(() => {{
                alert('✅ Enlace copiado al portapapeles\\n\\nAhora pégalo en WhatsApp');
            }});
        }}
    </script>
</body>
</html>
'''
        
        # Guardar archivo HTML
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"\n✅ Reporte HTML generado: {html_file}")
        print(f"📁 Las imágenes se han copiado a: {images_report_dir}")
        return str(html_file)
    
    def generate_whatsapp_link(self, html_file_path):
        """
        Genera un mensaje listo para copiar y pegar en WhatsApp
        
        Returns:
            str: Texto listo para WhatsApp
        """
        # Convertir ruta a URL absoluta
        absolute_path = Path(html_file_path).absolute()
        
        # Crear mensaje para WhatsApp
        whatsapp_message = f"""📊 *REPORTE DE VENTAS - RPA*

✅ El análisis ha sido completado exitosamente.

📁 *Para ver el reporte completo:*
1. Copia este enlace: 
`file:///{absolute_path}`

2. Pega el enlace en tu navegador web (Chrome, Edge, etc.)

3. También puedes ver las imágenes en la carpeta:
`outputs/graficos/`

🤖 Reporte generado automáticamente por RPA
📅 {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
"""
        
        return whatsapp_message
    
    def open_in_browser(self, html_file_path):
        """
        Abre automáticamente el reporte en el navegador
        """
        try:
            file_url = f'file:///{Path(html_file_path).absolute()}'
            webbrowser.open(file_url)
            print("🌐 Reporte abierto en el navegador")
            return True
        except Exception as e:
            print(f"❌ Error al abrir navegador: {e}")
            return False
    
    def send_complete_report(self, to_number, dashboard_data, image_paths, summary_text):
        """
        Genera reporte HTML, lo abre y da instrucciones para WhatsApp
        """
        print("\n" + "="*60)
        print("📱 GENERANDO REPORTE PARA WHATSAPP")
        print("="*60)
        
        # 1. Generar reporte HTML
        html_file = self.generate_report_html(dashboard_data, image_paths, summary_text)
        
        # 2. Abrir en navegador automáticamente
        print("\n🌐 Abriendo reporte en el navegador...")
        self.open_in_browser(html_file)
        
        # 3. Generar mensaje para WhatsApp
        whatsapp_message = self.generate_whatsapp_link(html_file)
        
        # 4. Mostrar instrucciones para copiar y pegar
        print("\n" + "="*60)
        print("📋 INSTRUCCIONES PARA COMPARTIR EN WHATSAPP")
        print("="*60)
        print("\n1️⃣ Copia el siguiente mensaje:")
        print("-"*60)
        print(whatsapp_message)
        print("-"*60)
        
        print("\n2️⃣ Abre WhatsApp Web o tu celular")
        print("3️⃣ Pega el mensaje en el chat deseado")
        print("4️⃣ Envía el mensaje")
        
        # 5. Guardar mensaje en un archivo de texto
        txt_file = Path("outputs/reportes") / "mensaje_whatsapp.txt"
        txt_file.parent.mkdir(parents=True, exist_ok=True)
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write(whatsapp_message)
        print(f"\n💾 Mensaje guardado en: {txt_file}")
        
        print("\n" + "="*60)
        print("✅ REPORTE LISTO PARA COMPARTIR")
        print("="*60)
        
        return True