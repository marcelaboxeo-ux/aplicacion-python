# POO: orientada a objetos
# Paradigma: metodologia de desaarrollo
# Clase: plantilla para crear objetos
# Metodos: acciones que pueden hacer los objetos
# Atributos: caracterisicas de los objetos
# Objeto: instancia de una clase
# Instancia: proceso de creacion del objeto

#clase
class Humano:
    # metodo constructor se define
    # es el primer metodo en ejecutarse al crear una instancia
    # aqui se defines las caracteristicas de los objetos
    def __init__(self, nombre, edad, genero, altura, peso):
        # empaquetar los datos
        self.nombre = nombre
        self.edad = edad
        self.genero = genero
        self.altura = altura
        self.peso = peso

    def mostrar_informacion(self):
        print("-" * 50)
        print(f"nombre:{self.nombre}")
        print(f"edad:{self.edad}")
        print(f"genero:{self.genero}")
        print(f"altura:{self.altura}")
        print(f"peso:{self.peso}")

# instancias
# se deben crear fuera de la clase
humano1 = Humano("maria",25,"mujer",1.5,75)
humano1.mostrar_informacion()

humano2 = Humano("juan",27,"hombre",1.6,80)
humano2.mostrar_informacion()

humano3 = Humano("esteban",29,"hombre",1.9,70)
humano3.mostrar_informacion()