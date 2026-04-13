"""
Módulo para carga y validación de datos desde archivos Excel
"""

import pandas as pd
from pathlib import Path

class DataLoader:
    """Clase para gestionar la carga de datos desde Excel"""
    
    def __init__(self, file_path):
        """
        Inicializa el cargador de datos
        
        Args:
            file_path (str): Ruta al archivo Excel de ventas
        """
        self.file_path = Path(file_path)
        self.df_ventas = None
        self.df_vehiculos = None
        
    def load_sales_data(self):
        """
        Carga los datos de ventas desde el archivo Excel
        
        Returns:
            pd.DataFrame: DataFrame con los datos de ventas
        """
        try:
            if not self.file_path.exists():
                raise FileNotFoundError(f"Archivo no encontrado: {self.file_path}")
            
            # Cargar el archivo Excel
            self.df_ventas = pd.read_excel(self.file_path, engine='openpyxl')
            
            # Limpiar nombres de columnas
            self.df_ventas.columns = self.df_ventas.columns.str.strip()
            
            # Convertir Precio Venta sin IGV a numérico
            if 'Precio Venta sin IGV' in self.df_ventas.columns:
                self.df_ventas['Precio Venta sin IGV'] = pd.to_numeric(
                    self.df_ventas['Precio Venta sin IGV'].astype(str).str.replace(',', '.'),
                    errors='coerce'
                )
            
            # Convertir IGV a numérico
            if 'IGV' in self.df_ventas.columns:
                self.df_ventas['IGV'] = pd.to_numeric(
                    self.df_ventas['IGV'].astype(str).str.replace(',', '.'),
                    errors='coerce'
                )
            
            print(f"Datos cargados exitosamente: {len(self.df_ventas)} registros")
            print(f"Columnas disponibles: {list(self.df_ventas.columns)}")
            
            return self.df_ventas
            
        except Exception as e:
            print(f"Error al cargar datos: {e}")
            raise
    
    def load_vehicles_data(self, vehicles_file_path):
        """
        Carga los datos de vehículos si están en un archivo separado
        """
        try:
            vehicles_path = Path(vehicles_file_path)
            if vehicles_path.exists():
                self.df_vehiculos = pd.read_excel(vehicles_path, engine='openpyxl')
                print(f"Datos de vehículos cargados: {len(self.df_vehiculos)} registros")
                
                if 'ID_Vehículo' in self.df_ventas.columns and 'ID' in self.df_vehiculos.columns:
                    self.df_ventas = self.df_ventas.merge(
                        self.df_vehiculos[['ID', 'MARCA', 'MODELO']], 
                        left_on='ID_Vehículo', 
                        right_on='ID', 
                        how='left'
                    )
                    print("Datos combinados exitosamente")
            else:
                print("Archivo de vehículos no encontrado")
                
            return self.df_ventas
            
        except Exception as e:
            print(f"Error al cargar vehículos: {e}")
            return self.df_ventas
    
    def validate_data(self):
        """
        Valida que los datos tengan las columnas necesarias
        """
        required_columns = ['Sede', 'Precio Venta sin IGV', 'Cliente', 'Canal', 'Segmento']
        
        missing_columns = [col for col in required_columns if col not in self.df_ventas.columns]
        
        if missing_columns:
            print(f"Columnas faltantes: {missing_columns}")
            print(f"Columnas disponibles: {list(self.df_ventas.columns)}")
            return False
        
        return True