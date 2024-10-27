from datos import conexion_db
data = conexion_db.Conect()
from decimal import Decimal
import re


def priceCom(juegos, id_servidor):
    for item in juegos:
        precios = []
        nombre_juego = item['juego']
        precio_raw = item['precio']
        precio_juego = int(re.sub(r'[^\d]', '', precio_raw))
        name = data.getName(nombre_juego)
        if name is not None:
            if nombre_juego in name[1]:
                if name:
                    precios = data.getPrecios(name[0])
                    #print(name)
                    #print('precios db', precios)
                    if precios:
                        precios = [Decimal(precio) for precio in precios]
                        if precio_juego  not in precios:
                            juego_nuevo_dato = [nombre_juego, precio_juego, item['fecha']]
                            data.add_juego_lista(id_servidor ,juego_nuevo_dato)

                        if len(precios) > 1:
                            if precio_juego < min(precios):
                                array_item=(nombre_juego, precio_juego, item['fecha'])
                                return array_item
                            
                            elif precio_juego < (sum(precios) / len(precios)):
                                array_item=(nombre_juego, precio_juego, item['fecha'])
                                return array_item
                        
                        elif len(precios) == 1:
                            if precio_juego < precios[0]:
                                array_item=(nombre_juego, precio_juego, item['fecha'])
                                return array_item
                        
