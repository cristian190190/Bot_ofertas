import sys
import os
from datos import conexion_db
from integracion.Souls.main import scrap
from datos.main_db import priceCom


data = conexion_db.Conect()
"""
juego = scrap('dark souls 3')
priceCom(juego)
"""
serdivor = 1296600250303123559
ofertas = []

def verificar_oferta(id_servidor):
    juegos = data.obtener_lista_reciente(id_servidor)
    for juego in juegos:
        lista = scrap(juego[0])
        datos = priceCom(lista, id_servidor)
        if datos != None:
            ofertas.append(datos)
    
    return ofertas


""""
lol = verificar_oferta(serdivor)
print(f"retorno final: {lol}")
"""