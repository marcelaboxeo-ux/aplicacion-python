import sys 
import re
from PyQt5.QtGui import *
from PyQt5.QtWidgets import * 
from PyQt5.uic import loadUi 

#clase
class Formulario(QMainWindow):
    #contructor de la clase
    def __init__(self):
        #constructor de la clase heredada
        super().__init__()
        #cargar la interfaz
        loadUi(r"C:\Users\guaso\OneDrive\Escritorio\python marce\formulario\formulario.ui",self)
        #topar la cantidad de caracteres
        self.txtnombre.setMaxLength(35)
        self.txtpaterno.setMaxLength(25)
        self.txtmaterno.setMaxLength(25)
        self.txtcorreo.setMaxLength(60)
        self.txttelefono.setMaxLength(10)
        # validador numerico
        self.txttelefono.setValidator(QIntValidator())
        # vincular el frontend con el backend
        self.btnaceptar.clicked.connect(self.aceptar)
        self.btncancelar.clicked.connect(self.cancelar)

    def aceptar(self):
        #guardar los datos de variables
        nombre = self.txtnombre.text()
        paterno = self.txtpaterno.text()
        materno = self.txtmaterno.text()
        correo = self.txtcorreo.text()
        telefono = self.txttelefono.text()

        # validar que todas las cajas esten validadas
        #si no todas las variables estan capturadas, devuelve TRUE
        if not all([nombre,paterno,materno]):
            QMessageBox.warning(self,"Atencion","Capture el nombre completo ")
            return
        
        #variable de apoyo regex nombre completo
        validacionNCompleto = self.validar_nombre()

        if validacionNCompleto == False:
             QMessageBox.warning(self,"Atencion","Corrobore el nombre completo del usuario")
             return

        
        if len(correo) <= 0:
             QMessageBox.warning(self,"Atencion","Capture un correo electronico")
             return
        

        #variable de apoyo regex correo
        #esta variable almacenara lo que devuelva el metodo (resultado)
        validacioncorreo = self.validar_correo()

        if validacioncorreo == False:
            QMessageBox.warning(self,"Atencion","El correo no tiene un formato valido")
        
        if len(telefono) <= 0:
             QMessageBox.warning(self,"Atencion","El campo del celular esta vacio")
             return
        
        if len(telefono) != 10:
             QMessageBox.warning(self,"Atencion","El telefono debe ser a 10 digitos")
             return
        
        #si llegamos hasta aqui  las validadciones son exitosas
        QMessageBox.information(self,"Regristro","Validaciones exitosas")

    def cancelar(self):
         #limpiar las cajas
         self.txtnombre.clear()
         self.txtpaterno.clear()
         self.txtmaterno.clear()
         self.txtcorreo.clear()
         self.txttelefono.clear()

    def validar_nombre(self):
        #validar al contexto de esta app
        texto = self.txtnombre.text() + self.txtpaterno.text() + self.txtmaterno.text()

        # Expresión regular que permite solo letras, tildes y espacios
        if re.match("^[A-Za-záéíóúÁÉÍÓÚüÜñÑ .]*$", texto):
            return True
        else:
            return False

    def validar_correo(self):
            # Obtener el texto del QLineEdit
            correo = self.txtcorreo.text()

            # Expresión regular para validar un correo electrónico
            patron = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
            
            # Validar correo con el patrón
            if re.match(patron, correo):
                return True
            else:
                return False

#estructura de arranque
if __name__ =="__main__":
    #instancia para el backend
    app = QApplication(sys.argv)
    #instancia para el frondtend
    formulario = Formulario()
    #muestro la interfaz
    formulario.show()
    #ejecuto la app a nivel logico
    app.exec()