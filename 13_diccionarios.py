# Diccionarios
# es una estructura que te permite almacenar informacion
# a traves de Clave:Valor, esta inspirado en JSON
# se considera que es un arreglo de mas de una dimension
# ya que puede tener varios campos y profundidad

# importacion de librerias
import json
import os 

# declarar diccionarios

prospecto1 = {"nombre":"maria",
              "curso":"python",
              "edad": 20,
              "whatsapp": 3313467985}

prospecto2 = {"nombre":"juan",
              "curso":"mysql",
              "edad": 22,
              "whatsapp": 334591029}

prospecto3 = {"nombre":"esteban",
              "curso":"java",
              "edad": 21,
              "whatsapp": 3398543265}

# crear un diccionario general con todos los prospectos

prospectos = {"pros1":prospecto1,
              "pros2":prospecto2,
              "pros3":prospecto3}

print(prospecto1)

#crear un archivo JSON con los prospectos
with open (r"C:\Users\guaso\OneDrive\Escritorio\python marce\prospctos.json","w") as archivo:
    json.dump(prospectos, archivo, indent=4)

print("archivo JSON creado con exito")