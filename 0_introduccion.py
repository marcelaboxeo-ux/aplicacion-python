# comentario de una linea

'''
python es un lenguaje multiplataforma y multiparadigma 
esto es un comentario de varias lineas
se requiere de un interprete para ejecutar python
'''

"""
ctrl + aumentar fuente
ctrl - disminuir fuente
ctrl n nuevo archivo
ctrl s guardar como
alt z acoplar codigo al tamaño del monitor
"""

'''
en python se pueden instala librerias ( son complemento del lenguaje)
para crear soluciones o sofware mas robusto

el comando es "pip"(windows) "pip3" (mac)

revisar mis paquetes "pip list"
'''

'''
pip install pandas
pip install openpyxl
pip install image
pip install pillow
pip install pyqt5
'''

import sys

def verificar_librerias():
    librerias = {
        "pandas": "pandas",
        "openpyxl": "openpyxl",
        "PIL (Pillow)": "PIL",
        "PyQt5": "PyQt5"
    }
    
    print(f"--- Verificando en Python {sys.version.split()[0]} ---")
    
    for nombre_comun, nombre_import in librerias.items():
        try:
            __import__(nombre_import)
            print(f"✅ {nombre_comun}: Instalada correctamente.")
        except ImportError:
            print(f"❌ {nombre_comun}: NO encontrada.")

if __name__ == "__main__":
    verificar_librerias()