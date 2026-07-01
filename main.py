# Autor: Marcela Valera
# Python 3.9.7 - QT%
# Librerias
# pip install pyintaller
import sys 
import pandas
import json
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import *

# Clases
class Aplicacion(QMainWindow):
    # Constructor de la clase
    def __init__(self):
        # Constructor de la clase QMainWindows
        super().__init__()
        # Vincular la interfaz de QT
        loadUi(r"C:\Users\guaso\OneDrive\Escritorio\python marce\Aplicacion\interfaz.ui",self)
        # Vincular los metodos a la interfaz
        self.btnRegistrar.clicked.connect(self.registrar)
        self.btnBuscar.clicked.connect(self.buscar)
        self.btnEliminar.clicked.connect(self.eliminar)
        self.btnCancelar.clicked.connect(self.cancelar)
        self.btnExportar.clicked.connect(self.exportar)

        # Mandar llamar la carga de los datos
        self.importar()
        self.mostrar_datos()
        # Validar las cajas
        self.txtID.setValidator(QIntValidator())
        self.txtCantidad.setValidator(QIntValidator())
        self.txtPrecio.setValidator(QDoubleValidator())
        # Bloquear el boton de cancelar
        self.btnEliminar.setEnabled(False)

    def importar(self):
        try:
            # Intentar cargar el archivo a nivel digital
            with open("C:/Users/guaso/OneDrive/Escritorio/python marce/Aplicacion/inventario.json","r") as archivo:
                print("datos cargados a nivel digital")
                return json.load(archivo)
        except FileNotFoundError:
            QMessageBox.warning(self,"Error","Error al cargar los datos")

    def mostrar_datos(self):
        # Objeto que recibe los datos cargados al sistema
        inventario = self.importar()
        # Limpiar la tabla
        self.tabla.setRowCount(0)
        # Llenar la tabla con datos 
        # Enumerate = me dice cuantos registros tiene el inventario
        for fila, dato in enumerate(inventario):
            # Agregar una nueva fila
            self.tabla.insertRow(fila)
            # Anadir los datos a la fila
            self.tabla.setItem(fila,0,QTableWidgetItem(str(dato["ID"])))
            self.tabla.setItem(fila,1,QTableWidgetItem(str(dato["PRODUCTO"])))
            self.tabla.setItem(fila,2,QTableWidgetItem(str(dato["CANTIDAD"])))
            self.tabla.setItem(fila,3,QTableWidgetItem(str(dato["PRECIO"]))) 

    def registrar(self):
        try:
            # Guardar los datos del frontend
            id = int(self.txtID.text())
            producto = str(self.txtProducto.text())
            cantidad = int(self.txtCantidad.text())
            precio = float(self.txtPrecio.text())
            # Cargar el inventario
            inventario = self.importar()

            # Validar que el ID no se haya registrado previamente
            if any(fila["ID"] == id for fila in inventario):
                QMessageBox.warning(self,"Error","El ID ya se utilizo")
                return # Salir del metodo
            
            # Validar que el PRODUCTO no se haya registrado previamente
            if any(fila["PRODUCTO"] == producto for fila in inventario):
                QMessageBox.warning(self,"Error","El producto ya se registro")
                return # Salir del metodo
            
            # Crear un diccionario para el registro
            registro = {"ID":id,
                        "PRODUCTO":producto,
                        "CANTIDAD":cantidad,
                        "PRECIO":precio}
            
            # Enviar ese registro
            inventario.append(registro)

            # Refrescar los datos del inventario 
            self.guardar(inventario)

            self.limpiar()

            QMessageBox.warning(self,"Registro","Registro aplicado con exito")
            
            self.mostrar_datos()

        except ValueError:
            QMessageBox.warning(self,"Error","Ingrese datos validos")

    def buscar(self):
        try:
            # Guardar el valor de la caja
            id = int(self.txtID.text())
            # Validar que sea un numero mayor a 0
            if id <= 0:
                QMessageBox.warning(self,"Error","Capture un ID mayor a 0")
                return #salir
            # Cuando el ID es mayor a 0, intentar buscarlo
            inventario  = self.importar()
            # Declarar una variable booleana para saber si encontro el ID
            encontrado = False
            # Recorrer los registros en el inventario
            for producto in inventario:
                # Por cada registro revisar si el ID ingresado existe en esa fila
                if producto ["ID"] == id:
                    # si encontre el ID
                    # Enviar los datos de ese registro al frontend
                    self.txtProducto.setText(producto["PRODUCTO"])
                    self.txtCantidad.setText(str(producto["CANTIDAD"]))
                    self.txtPrecio.setText(str(producto["PRECIO"]))
                    # Cambiar la bandera (booleano) a VERDADERO
                    encontrado = True
                    # Habilitar el boton de Eliminar
                    self.btnEliminar.setEnabled(True)
                    # Bloquear la caja del ID
                    self.txtID.setEnabled(False)
                    # Mensaje
                    QMessageBox.information(self,"Atencion","Producto encontrado con exito")
                    # Frenar el ciclo
                    break

            # Validar si encontrado sigue siendo falsa
            if encontrado == False: 
                QMessageBox.warning(self,"Atencion","El ID ingresado no existe")


        except ValueError:
            QMessageBox.warning(self,"Error","Capture un ID valido")


    def eliminar(self):
        try:
            id = int(self.txtID.text())

            inventario = self.importar()

            # Lista por comprension
            # vamos a obtener un arreglo con los IDs diferentes al ingresado
            # Es decir conservar unicamente los IDs que si me interesan
            # Datos de interes = lo que es diferente del ID ingresado
            movimiento = [p for p in inventario if p["ID"] != id]

            # Para determinar si se llevo a cabo una eliminacion...
            # Debemos comparar la longitud del movimiento vs inventario
            if len(movimiento) == len(inventario):
                QMessageBox.information(self,"Atencion","El ID no existe")
            else:
                # Si llega  a este apartado el ID si existe
                # Entonces, vamos a escribir el arreglo "movimiento"
                # como el nuevo archivo base
                self.guardar(movimiento)
                # Mensaje
                QMessageBox.information(self,"Atencion","Se elimino el registro")
                # Refrescar el frontend
                self.mostrar_datos()
                # Limpiar las cajas
                self.limpiar()


        except ValueError:
            QMessageBox.warning(self,"Error","Capture un ID valido")

    def cancelar(self):
        # Mandar llamar la limpieza y un mensaje
        self.limpiar()
        QMessageBox.information(self,"Atencion","Se cancelo la operacion")

    def limpiar(self):
        self.txtID.clear()
        self.txtProducto.clear()
        self.txtCantidad.clear()
        self.txtPrecio.clear()
        self.btnEliminar.setEnabled(False)
        self.txtID.setEnabled(True)

    def guardar(self, inventario):
        with open("C:/Users/guaso/OneDrive/Escritorio/python marce/Aplicacion/inventario.json","w") as archivo:
            json.dump(inventario, archivo, indent=4)

    def exportar(self):
        # Validar que haya datos por exportar
        if self.tabla.rowCount() == 0:
            QMessageBox.warning(self,"Aviso","No hay datos por exportar")
            return
        
        # Exportar los datos del frontend a un archivo
        # Arreglo para guardar los datos a exportar
        filas = []
        # Extraer los nombres de las columnas de la tabla del frontend
        columnas = [self.tabla.horizontalHeaderItem(i).text()
                    for i in range(self.tabla.columnCount())]

        # Ciclo para enviar los datos al documento

        # Ciclo para recorrer las filas
        # self.tabla.rowCount() = la cantidad de filas que tiene la tabla
        # self.tabla.columnCount() = la cantidad de columnas que tiene la tabla
        for fila in range(self.tabla.rowCount()):
            # Diccionario con los datos involucrados
            datos = {}
            # Ciclo para recorrer las celdas de cada fila
            for columna in range(self.tabla.columnCount()):
                # Guardar el valor de la celda donde me encuentro (fila/columna)
                dato = self.tabla.item(fila,columna)
                # El 'dato' binario de la columna X lo envio al diccionario
                # Va a existir un diccionario por cada fila en la tabla
                # Se intenta extraer el texto, si el binario esta vacio manda ""
                datos[columnas[columna]] = dato.text() if dato else ""
            # Enviar el diccionario al arreglo
            filas.append(datos)

        # Crear una DataFrame (matriz) de Pandas
        df = pandas.DataFrame(filas)

        # Seleccionar el formato y ubicación
        opciones = "Excel (*.xlsx);;CSV (*.csv);;JSON (*.json);;HTML (*.html)"

        ruta, filtro = QFileDialog.getSaveFileName(self,"Exportar","",opciones)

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
                    self.guardar_con_estilo(df,"Reporte Productos en Inventario",ruta) 

                QMessageBox.information(self,"Exportación","Exportación generada con éxito")
            except Exception as error:
                QMessageBox.warning(self,"Error",f"Se presentó el error:{error}") 

    def guardar_con_estilo(self,df_resultado,titulo,ruta):
        estilo_css = """
        <style>
            /* ===== ESTILO GENERAL ===== */
            body {
                margin: 0;
                padding: 40px 20px;
                font-family: 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
                color: #e6f1f8;
                display: flex;
                flex-direction: column;
                align-items: center;
            }

            /* ===== TÍTULO ===== */
            h2 {
                font-size: clamp(1.8rem, 3vw, 2.5rem);
                margin-bottom: 25px;
                text-align: center;
                letter-spacing: 1px;
                background: linear-gradient(90deg, #00c6ff, #0072ff);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }

            /* ===== TABLA ===== */
            table {
                width: 100%;
                max-width: 1000px;
                border-collapse: collapse;
                border-radius: 14px;
                overflow: hidden;
                background: rgba(255, 255, 255, 0.05);
                backdrop-filter: blur(12px);
                box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
                transition: transform 0.3s ease;
            }

            table:hover {
                transform: scale(1.01);
            }

            /* ===== ENCABEZADOS ===== */
            th {
                padding: 16px;
                text-align: left;
                font-weight: 600;
                text-transform: uppercase;
                font-size: 0.85rem;
                letter-spacing: 0.8px;
                background: linear-gradient(90deg, #0072ff, #00c6ff);
                color: #ffffff;
            }

            /* ===== CELDAS ===== */
            td {
                padding: 14px 16px;
                font-size: 0.95rem;
                border-bottom: 1px solid rgba(255, 255, 255, 0.08);
                transition: background 0.25s ease, transform 0.2s ease;
            }

            /* Efecto hover en filas */
            table tr:hover td {
                background: rgba(0, 198, 255, 0.08);
                transform: scale(1.01);
            }

            /* Filas alternadas */
            table tr:nth-child(even) td {
                background: rgba(255, 255, 255, 0.03);
            }

            /* Responsividad */
            @media (max-width: 768px) {
                table {
                    font-size: 0.85rem;
                }
                
                th, td {
                    padding: 10px;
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

        with open(ruta, "w", encoding="utf-8") as archivo:
            archivo.write(contenido_html)

# Estructura de arranque
if __name__ == "__main__":
    app = QApplication(sys.argv)
    aplicacion = Aplicacion()
    aplicacion.show()
    app.exec()