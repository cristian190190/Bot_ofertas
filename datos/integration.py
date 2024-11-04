import sys
import os
from datos import conexion_db
from integracion.Souls.main import scrap
from datos.main_db import priceCom
import matplotlib.pyplot as plt
from decimal import Decimal


data = conexion_db.Conect()

#serdivor = 1296600250303123559


def verificar_oferta(id_servidor):
    ofertas = []
    juegos = data.obtener_lista_reciente(id_servidor)
    for juego in juegos:
        lista = scrap(juego[0])
        datos = priceCom(lista, id_servidor, juego[0])
        if datos != None:
            ofertas.append(datos)

    return ofertas


def makeGraphic(nombre, data):
    data.sort(key=lambda x: x[1])
    precios = [precio for precio, fecha in data]
    fechas = [fecha for precio, fecha in data]
    nameTitle = nombre
    if len(precios)<2:
        return False
    else:
        plt.figure(figsize=(10, 6))
        plt.plot(fechas, precios, marker='o', linestyle='-', color='b')
        plt.xlabel('Fecha')
        plt.ylabel('Precio (CLP)')
        plt.title(f'Evolución del precio de {nameTitle}')
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.tight_layout() 
        plt.savefig("price_evolution.png")
        plt.close()
        return True

def generar_grafico(nombre_juego):
    id_juego = data.getName(nombre_juego)
    datos = data.getPreciosAndDates(id_juego[0])
    siono = makeGraphic(id_juego[1],datos)
    return siono

