import csv
import json
import os
import pandas as pd

class GestorArchivos:
    """Clase para gestionar archivos TXT, CSV y JSON"""

    def __init__(self, ruta_archivo):
        self.ruta_archivo = ruta_archivo
        self.tipo_archivo = self._detectar_tipo()
        self.dataframe = pd.DataFrame()

    def _detectar_tipo(self):
        if self.ruta_archivo.endswith('.txt'):
            return 'txt'
        elif self.ruta_archivo.endswith('.csv'):
            return 'csv'
        elif self.ruta_archivo.endswith('.json'):
            return 'json'
        else:
            raise ValueError("Archivo no soportado. Solo .txt, .csv o .json")

    def leer_txt(self):
        if not os.path.exists(self.ruta_archivo):
            raise FileNotFoundError(f"Archivo TXT no encontrado: {self.ruta_archivo}")
        with open(self.ruta_archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()
        self.dataframe = pd.DataFrame({'linea': contenido.splitlines()})
        return self.dataframe

    def leer_csv(self, delimiter=None):
        if not os.path.exists(self.ruta_archivo):
            raise FileNotFoundError(f"Archivo CSV no encontrado: {self.ruta_archivo}")
        if delimiter is None:
            with open(self.ruta_archivo, 'r', encoding='utf-8') as f:
                primera_linea = f.readline()
                delimiter = ';' if ';' in primera_linea else ','
        with open(self.ruta_archivo, newline='', encoding='utf-8') as f:
            filas = [fila for fila in csv.reader(f, delimiter=delimiter)]
        self.dataframe = pd.DataFrame(filas[1:], columns=filas[0]) if filas else pd.DataFrame()
        return self.dataframe

    def leer_json(self):
        if not os.path.exists(self.ruta_archivo):
            raise FileNotFoundError(f"Archivo JSON no encontrado: {self.ruta_archivo}")
        with open(self.ruta_archivo, 'r', encoding='utf-8') as f:
            datos = json.load(f)
        self.dataframe = pd.json_normalize(datos)
        return self.dataframe

    def procesar(self):
        if self.tipo_archivo == 'txt':
            return self.leer_txt()
        elif self.tipo_archivo == 'csv':
            return self.leer_csv()
        elif self.tipo_archivo == 'json':
            return self.leer_json()
