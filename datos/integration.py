import sys
import os
import  conexion_db 
data = conexion_db.Conect()
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from integracion.Souls.main import scrap
from main_db import priceCom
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