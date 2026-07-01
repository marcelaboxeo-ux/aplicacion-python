# clase
class Auto:
    #constructor
    def __init__(self,marca,modelo,año,motor,cantpuertas,color):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.motor = motor
        self.cantpuertas = cantpuertas
        self.color = color

    def encender(self):
        print(f"el auto {self.modelo} {self.color} a encendido...")
    def apagar(self):
        print(f"el auto {self.modelo} {self.color} fue apagado...")
    def acelerar(self):
        print(f"el auto {self.modelo} {self.color} esta acelerando...")
    def frenar(self):
        print(f"el auto {self.modelo} {self.color} freno...")

# instancia
auto = Auto("nissan", "versa", 2026, "estandar", 4, "azul")
auto.encender()
auto.acelerar()
auto.frenar()
auto.apagar()