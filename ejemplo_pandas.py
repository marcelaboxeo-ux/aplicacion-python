#pip install pandas
import pandas as pd

# Leer un archivo de excel
archivo = r"C:\Users\guaso\OneDrive\Escritorio\python marce\tablas\Empleados.xlsx"

# Verificar que se cargue el archivo
print("Archivo cargado con exito")

# Crea un DataFrame con base al archivo de excel
df = pd.read_excel(archivo)

# Imprimir el DataFrame
# print(df)

print("Resumen de datos de Presion Arterial")
print("Cantidad:", df["idempleado"].count())
print("Desviacion estandar:", df["presion"].std())
print("Minimo:", df["presion"].min())
print("Maximo:", df["presion"].max())