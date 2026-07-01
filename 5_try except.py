# try except
# es una herramienta que permite evaluar  proceso
# si por lo menos una linea de codigo del proceso genera error...
# entonces se controla tecnicamente

# identacion: sangria o espacios para estructurar el codigo

try:
    # aqui va el codigo que deseas intentar realizar
    x = int(input("ingresar el valor que se le aplicara potencia:"))
    potencia = int(input("ingresar el valor de la potencia:"))
    resultado = x ** potencia
    print(f"valor recibido{x} - potencia recibida {potencia} - resultado: {resultado}")
    
except Exception as error:
    #si el codigo del try genera error.. aqui se controla
    # as error = es el alias que le ponen al control
    print("ingresaste un valor con formato incorrecto")

