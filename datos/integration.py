import sys
import os
import  conexion_db 
data = conexion_db.Conect()
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from integracion.Souls.main import scrap
from main_db import priceCom

juego = scrap('dark souls 3')

priceCom(juego)

def verificar_oferta(id_servidor):
    
    juegos = data.obtener_lista_reciente(id_servidor)

    for juego in juegos:
        nombre = juegos[0]
        