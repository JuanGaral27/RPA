
# RPA Project - Automatización de Procesos

Este repositorio contiene una solución de **Automatización Robótica de Procesos (RPA)** desarrollada en Python. El proyecto está diseñado para optimizar 
flujos de trabajo mediante la manipulación de datos, generación de reportes y automatización de tareas repetitivas.

## 🚀 Estructura del Proyecto

La arquitectura del repositorio está organizada de la siguiente manera:

  * **`src/`**: Contiene el núcleo de la lógica de automatización y módulos auxiliares.
  * **`data/`**: Carpeta destinada a los archivos de entrada (Excel, CSV, JSON) que procesa el robot.
  * **`outputs/`**: Almacena los resultados generados por la automatización (reportes, logs, archivos procesados).
  * **`main.py`**: Punto de entrada principal para ejecutar el flujo completo del RPA.

## 🛠️ Tecnologías Utilizadas

  * **Python 3.x**: Lenguaje principal.
  * **Pandas**: Para la manipulación y análisis de estructuras de datos.
  * **Selenium/Playwright**: (Si aplica) Para la automatización de navegación web.
  * **Openpyxl**: Para la gestión avanzada de archivos Excel.

```bash
pip install -r requirements.txt
```

1.  **Clonar el repositorio:**

    ```bash
    git clone https://github.com/JuanGaral27/RPA.git
    cd RPA
    ```

2.  **Configurar datos:**
    Coloca los archivos necesarios para el proceso en la carpeta `/data`.

3.  **Ejecutar:**

    ```bash
    python main.py
    ```
