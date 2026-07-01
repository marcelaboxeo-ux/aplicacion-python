import os
import sys
import pandas
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUi


# Clase
class Tabla(QMainWindow):
    # Constructor de la clase principal
    def __init__(self):
        # Constructor de la clase heredada
        super().__init__()
        # Cargar la interfaz externa
        loadUi(r"C:\Users\guaso\OneDrive\Escritorio\python marce\tablas\ventana.ui",self)
        #vincular los metodos a los botones
        self.btnImportar.clicked.connect(self.importar)
        self.btnCancelar.clicked.connect(self.cancelar) 
        self.btnExportar.clicked.connect(self.exportar)
        

    def importar(self):
        # Cuadro de dialogo
        ruta, _ = QFileDialog.getOpenFileName(self,
                                              "Seleccionar archivo",
                                              "",
                                              "Archivos soportados (*.xlsx *.xls *.csv *.json)")
        # Verificar que se haya seleccionado un archivo
        if ruta:
            # Intentar cargar los datos a la tabla
            try:
                # Obtener la extension del archivo
                extension = os.path.splitext(ruta)[1].lower()
                # Verificar que extension del archivo
                if extension in [".xlsx",".xls"]:
                    df = pandas.read_excel(ruta)
                elif extension == ".csv":
                    try:
                        df = pandas.read_csv(ruta, encodind="utf-8")
                    except UnicodeDecodeError:
                        df = pandas.read_csv(ruta, encoding="latin-1")
                elif extension == ".json":
                    df = pandas.read_json(ruta)
                else:
                    QMessageBox(self, "Atencion","Formato no soportado")
                    return 
                # Configurar las dimensiones de la tabla
                self.tablaDatos.setRowCount(df.shape[0])
                self.tablaDatos.setColumnCount(df.shape[1])
                self.tablaDatos.setHorizontalHeaderLabels(list(df.columns))
                # Llenar la tabla con datos
                # Ciclo para las filas
                for f in range(df.shape[0]): 
                    # Ciclo para las celdas
                    for c in range(df.shape[1]):
                        # Extraer el valor del archivo
                        # iloc = index location
                        valor = str(df.iloc[f,c])
                        # Enviar el valor a la tabla del frontend
                        self.tablaDatos.setItem(f,c,QTableWidgetItem(valor))

                QMessageBox.warning(self,"Importacion","Datos cargados con exito")

            except Exception as error: 
                QMessageBox.warning(self,"Error",f"Error al cargar los datos:{error}")

    def cancelar(self):
        # Limpiar la interfaz
        self.tablaDatos.clearcontents()
        # Establecer columnas y filas a cero
        self.TablaDatos.setColumncount(0)
        self.tablaDatos.setrowCount(0)
        # Mensaje
        QMessageBox.informacion(self,"Datos","se restablecio la interfaz")
        
    def exportar(self):
        # Validar que haya datos por exportar
        if self.tablaDatos.rowCount() == 0:
            QMessageBox.warning(self,"Aviso","no hay datos por exportar")
            return
        
        # Exportar los datos del frondtend a un archivo
        # Arreglo para guardar los datos a exportar
        filas = []
        # Extraer los nombres de las columnas del frondtend
        columnas = [self.tablaDatos.horizontalHeaderItem(i).text()
                    for i in range(self.tablaDatos.columnCount())]
        
        # Ciclo para emplear los datos al documento
        # Ciclo para recorrer las filas
        # self.tabla.rowCount() = la cantidad de filas que tiene la tabla
        # self.tabla.columnCount() = la cantidad de columnas que tiene la tabla
        for fila in range(self.tablaDatos.rowCount()):
            # Diccionario con los datos involucrados
            datos = {}
            # Ciclo para recorrer las celdas de cada fila
            for columna in range(self.tablaDatos.columnCount()):
                 # Guardar el valor de la celda donde me encuentro (fila/columna)
                 dato = self.tablaDatos.item(fila,columna)
                 # El dato   binario de la columna X lo envio al diccionario
                 # Va existir un diccionario por cada fila en la tabla
                 # Se intenta extraer el texto, si el binario esta vacio manda ""
                 datos[columnas[columna]] = dato.text() if dato else ""
            # Enviar el diccionario al arreglo
            filas.append(datos)
        # Crear un DataFrame de pandas
        df = pandas.DataFrame(filas)

        # Seleccionar el formato y ubicacion
        opciones = "Excel (*.xlsx);;CSV (*.csv);;JSON (*.json);;HTML (*.html)"

        ruta, filtro = QFileDialog.getSaveFileName(self, "Exportar", "", opciones)

        # Devuelve verdadero si la ruta es valida
        if ruta:
            try:
                # Exportar al formato seleccionado
                if "Excel" in filtro:
                    df.to_excel(ruta, index=False)
                elif "CSV" in filtro:
                    df.to_csv(ruta, index=False)
                elif "JSON" in filtro:
                    df.to_json(ruta, indent=4)
                elif "HTML" in filtro:
                    df.to_html(ruta, index=False)
                    # Mandar llamar el metodo para el estilo
                    self.guardar_con_estilo(df,"Reporte Python HTML CSS",ruta)

                    QMessageBox.information(self, "Exportacion", "Exportacion generada con exito")
            except Exception as error:
                QMessageBox.warning(self,"Error",f"Se presento el error:{error}")

    def guardar_con_estilo(self,df_resultado,titulo,ruta):
        estilo_css = """
         <style>
                        /* ===== PALETA DE COLORES FRÍOS ===== */
            :root {
            --primary: #0f2027;
            --secondary: #203a43;
            --accent: #2c5364;
            --highlight: #00c6ff;
            --soft: #e6f7ff;
            --text: #f0f8ff;
            }

            /* ===== BODY ===== */
            body {
            margin: 0;
            padding: 40px 20px;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, var(--primary), var(--secondary), var(--accent));
            background-size: 400% 400%;
            animation: gradientMove 12s ease infinite;
            color: var(--text);
            display: flex;
            flex-direction: column;
            align-items: center;
            min-height: 100vh;
            }

            /* Animación sutil del fondo */
            @keyframes gradientMove {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
            }

            /* ===== TÍTULO ===== */
            h2 {
            font-size: 2.2rem;
            margin-bottom: 25px;
            letter-spacing: 1px;
            text-transform: uppercase;
            background: linear-gradient(90deg, #00c6ff, #0072ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            animation: fadeIn 1.2s ease-in-out;
            }

            /* ===== TABLA ===== */
            table {
            width: 90%;
            max-width: 1000px;
            border-collapse: collapse;
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(12px);
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 15px 35px rgba(0, 198, 255, 0.2);
            animation: fadeInUp 1s ease;
            transition: transform 0.3s ease;
            }

            table:hover {
            transform: scale(1.01);
            }

            /* ===== ENCABEZADOS ===== */
            th {
            background: linear-gradient(90deg, #0072ff, #00c6ff);
            color: white;
            padding: 16px;
            text-align: left;
            font-size: 1rem;
            letter-spacing: 0.5px;
            }

            /* ===== CELDAS ===== */
            td {
            padding: 14px 16px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.08);
            font-size: 0.95rem;
            transition: background 0.3s ease, transform 0.2s ease;
            }

            /* Filas alternadas */
            tr:nth-child(even) td {
            background-color: rgba(255, 255, 255, 0.03);
            }

            /* Efecto hover */
            tr:hover td {
            background: rgba(0, 198, 255, 0.15);
            transform: scale(1.01);
            cursor: pointer;
            }

            /* ===== ANIMACIONES ===== */
            @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-10px); }
            to { opacity: 1; transform: translateY(0); }
            }

            @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(25px); }
            to { opacity: 1; transform: translateY(0); }
            }

            /* ===== RESPONSIVE ===== */
            @media (max-width: 768px) {
            table {
                width: 100%;
                font-size: 0.85rem;
            }

            th, td {
                padding: 10px;
            }

            h2 {
                font-size: 1.6rem;
            }
            }
        </style>
        """

        tabla_html = df_resultado.to_html(index=False) 

        contenido_html = f"""
        <html>
            <head>
                <meta charset="UTF-8">  
                <title>{titulo}</title>
                {estilo_css}
            </head>
            <body>
                <h2>{titulo}</h2>
                {tabla_html}
            </body>
        </html>
        """

        with open(ruta,"w", encoding="utf-8") as archivo:
            archivo.write(contenido_html)

# Estructura de arranque
if __name__ =="__main__":
    app = QApplication(sys.argv)
    tabla = Tabla()
    tabla.show()
    app.exec()