import  conexion_db 
data = conexion_db.Conect()
from decimal import Decimal
import re
"""

while True:

    print("\n\n--- Menu de prueba --- \n\n",
        "Seleccione una opcion \n",
        "1. lista seguimiento completa \n",
        "2. listar Juego mas reciente\n",
        "3. Agregar juego \n",
        "4. Quitar juego \n",
        "5. Salir \n")
    opcion = int(input('opcion: '))

    if opcion == 1:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        lista = data.obtener_lista_completa(id_servidor)
        for i in lista:
            print(i)

    if opcion == 2:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        lista = data.obtener_lista_reciente(id_servidor)
        for i in lista:
            print(i)

    if opcion == 3:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        nombre = input("Nombre juego: ")
        precio = float(input("Precio: $"))
        fecha = '2024-08-20'
        juego = [nombre, precio, fecha]
        print(juego[0])
        print(juego)
        data.add_juego_lista(id_servidor, juego)

    if opcion ==4:
        id_servidor = int(input("Ingrese el id del servidor de discord: "))
        nombre = input("Nombre juego: ")
        precio = 8000
        fecha = '2024-08-20'
        juego = [nombre, precio, fecha]
        data.delete_juego_lista(id_servidor,juego)
    
    if opcion == 5:
        data.cerrar_conexion()
        break
"""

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
                                """
                                print('ALARMAAAAAAAAAAAAAAAAAAAAAA')
                                print(f"nombre: {name[1]}")
                                print(f"base de datos: {precios}")
                                print(f"precio scrping: {precio_juego}")
                                """
                                array_item=(nombre_juego, precio_juego, item['fecha'])
                                return array_item
                            
                            elif precio_juego < (sum(precios) / len(precios)):
                                """
                                print('ALARMAAAAAAAAAAAAAA media')
                                print(f"nombre: {name[1]}")
                                print(f"base de datos: {precios}")
                                print(f"precio scrping: {precio_juego}")
                                """
                                array_item=(nombre_juego, precio_juego, item['fecha'])
                                return array_item
                        
                        elif len(precios) == 1:
                            if precio_juego < precios[0]:
                                """
                                print('ALARMAAAAAAAAAAAAAAAAAAAAAA   unico')
                                print(f"nombre: {name[1]}")
                                print(f"base de datos: {precios}")
                                print(f"precio scrping: {precio_juego}")
                                """
                                array_item=(nombre_juego, precio_juego, item['fecha'])
                                return array_item
                        




