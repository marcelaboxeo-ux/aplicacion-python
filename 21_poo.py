class Chat:
    def __init__(self):
        # Mandar llamar el método inicial de la conversación
        self.iniciar()

    def iniciar(self):
        print("Hola, bienvenido")
        self.nombre = input("Dime tu nombre, por favor: ")
        if len(self.nombre) != 0:
            print(f"Me da mucho gusto atenderte {self.nombre}")
            self.cursos()
        else:
            print("Lo siento es necesrio saber quién eres para continuar...")    

    def temarios(self):
        print("Estos son los temarios: \n")
        print("Python: www.python.com \n")
        print("Java: www.java.com \n")
        print("C#: www.c-sharp.com \n")

    def ejecutivo(self):
        print("Te enlazaré con un ejecutivo... \n")
        print("WhatsApp:+ 52 333333333")

    def cursos(self):
        cursos_vigentes = ["1-Python","2-Java","3-C#"]
        
        print("Estos son los cursos disponibles:")
        
        for c in cursos_vigentes:
            print(c)
        
        print("¿Te gustaría ver los temarios o hablar con un ejecutivo? \n")
        
        print("Opciones: 1) Temarios 2) Llamada con ejecutivo \n")

        respuesta = input("Ingrese una opción:")

        if respuesta == "1":
            self.temarios()
        elif respuesta == "2":
            self.ejecutivo()
        else:
            print("Ingresaste una opción NO valida")


# Instancia
chat = Chat()