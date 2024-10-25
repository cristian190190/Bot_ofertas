import mysql.connector 
from mysql.connector import Error

class Conect():
    def __init__(self):
        try:
            self.conexion = mysql.connector.connect(
                host= 'autorack.proxy.rlwy.net',
                port=44692,
                user='root',
                password='HpXFePrkFBCtFounAIlsPEIgEGfRxzRQ',
                db='railway'
            )
        except Error as ex:
            print(f" Error al intentar conexion: {ex}")
        if self.conexion:
            print("Conectando a la base de datos")
    
    def obtener_lista(self,id_servidor):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql ="""
                SELECT nom_juego, precio, fecha, categoria FROM Lista_de_Seguimiento ls 
                JOIN Servidor_Discord sd ON ls.id_servidor = sd.id_servidor 
                JOIN Juegos j ON ls.id_juego = j.id_juego WHERE sd.servidor = {}; 
                """
                cursor.execute(sql.format(id_servidor))
                resultados = cursor.fetchall()
                return resultados
            
            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")

    def add_juego(self,id_servidor,juego):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql_juego = """"
                INSERT INTO Juegos (juego, nom_juego, precio, fecha, categoria) 
                VALUES ({}, {}, {}, {}, {})
                """
                cursor.execute(sql_juego.format(juego[0], juego[1], juego[2], juego[3], juego[4]))

                sql_add_lista = """
                INSERT INTO Lista_de_Seguimiento (id_servidor, id_juego) 
                VALUES ({},{})
                """
                cursor.execute(sql_add_lista.format(id_servidor, juego[1]))
                
                print("Juego agregado a la lista de seguimiento con éxito.")

            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")


'''
conn = Conect()
id = 123456789012345678
lista = conn.obtener_lista(id)
for i in lista:
    print(i)

while True:
    conn = Conect()
    print("--- Menu de prueba --- \n\n",
        "Seleccione una opcion \n",
        "1. listar Juego \n",
        "2. Agregar juego \n",
        "3. Quitar juego \n",
        "4. Salir \n")
    opcion = int(input('opcion: '))

    if opcion == 1:
        id = int(input("Ingrese el id del servidor de discord: "))
        lista = conn.obtener_lista(id)
        for i in lista:
            print(i[1])
    
    if opcion == 4:
        break
        
    '''