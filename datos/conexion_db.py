import mysql.connector
from mysql.connector import Error
from datetime import datetime

class Conect():
    def __init__(self):
        try:
            self.conexion = mysql.connector.connect(
                host='autorack.proxy.rlwy.net',
                port=44692,
                user='root',
                password='HpXFePrkFBCtFounAIlsPEIgEGfRxzRQ',
                db='railway'
            )
        except Error as ex:
            print(f" Error al intentar conexion: {ex}")
        if self.conexion:
            print("Conectando a la base de datos")

    def obtener_lista_completa(self, id_servidor):
        self.conexion.reconnect()
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql = """
                SELECT j.nom_juego, dj.precio, dj.fecha
                FROM lista_seguimiento ls
                JOIN Juegos j ON ls.id_juego = j.id_juego
                JOIN datos_juego dj ON j.id_juego = dj.id_juego
                WHERE ls.id_servidor = {}
                """
                cursor.execute(sql.format(id_servidor))
                resultados = cursor.fetchall()
                return resultados

            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")
        


    def obtener_lista_reciente(self, id_servidor):
        self.conexion.reconnect()
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql = """
                SELECT j.nom_juego, dj.precio, dj.fecha 
                FROM lista_seguimiento ls 
                JOIN Juegos j ON ls.id_juego = j.id_juego 
                JOIN datos_juego dj ON j.id_juego = dj.id_juego 
                JOIN ( SELECT id_juego, MAX(id_dato) AS max_id_dato FROM datos_juego GROUP BY id_juego) 
                ult_dato ON dj.id_juego = ult_dato.id_juego 
                AND dj.id_dato = ult_dato.max_id_dato 
                WHERE ls.id_servidor = %s 
                ORDER BY j.nom_juego;
                """
                cursor.execute(sql, (id_servidor,))
                resultados = cursor.fetchall()
                return resultados

            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")
       


    def add_juego_lista(self, id_servidor, juego):
        self.conexion.reconnect()
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                query_juego = "SELECT id_juego FROM Juegos WHERE nom_juego = '{}'"
                cursor.execute(query_juego.format(juego[0]))
                juego_existente = cursor.fetchone()

                if juego_existente:
                    id_juego = juego_existente[0]
                    add_datos = "INSERT INTO datos_juego (id_juego, precio, fecha) VALUES ({}, '{}', '{}')"
                    cursor.execute(add_datos.format(id_juego, juego[1],juego[2]))

                    add_segimineto = "INSERT IGNORE INTO lista_seguimiento (id_servidor, id_juego) VALUES ({},{})"
                    cursor.execute(add_segimineto.format(id_servidor, id_juego))
                else:
                    add_juego = "INSERT INTO Juegos (nom_juego) VALUES ('{}');"
                    cursor.execute(add_juego.format(juego[0]))
                    id_juego = cursor.lastrowid

                    add_datos = "INSERT INTO datos_juego (id_juego, precio, fecha) VALUES ({}, {},'{}')"
                    cursor.execute(add_datos.format(id_juego, juego[1], juego[2]))

                    add_segimiento = "INSERT INTO lista_seguimiento (id_servidor, id_juego) VALUES ({}, {})"
                    cursor.execute(add_segimiento.format(id_servidor, id_juego))
                
                self.conexion.commit()
                print("Juego y datos añadidos correctamente a la lista de seguimiento.")
                 
            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")
                self.conexion.rollback()
       


    def delete_juego_lista(self, id_servidor, juego):
        self.conexion.reconnect()
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()
                query_juego = "SELECT id_juego FROM Juegos WHERE nom_juego = '{}'"
                cursor.execute(query_juego.format(juego))
                juego_existente = cursor.fetchone()
                id_juego = juego_existente[0]

                delete = "DELETE FROM lista_seguimiento WHERE id_servidor = {} AND id_juego = {}"
                cursor.execute(delete.format(id_servidor,id_juego))
                self.conexion.commit()

            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")
                self.conexion.rollback()
        

    def getName(self, nombre_juego):
        if self.conexion and self.conexion.is_connected():
            cursor = self.conexion.cursor()
            consulta = "SELECT id_juego, nom_juego FROM Juegos WHERE nom_juego = %s"
            cursor.execute(consulta, (nombre_juego,))
            resultado = cursor.fetchone() 
            if resultado:
                return resultado
            else:
                return None 
        else:
            print("Error: No hay conexión a la base de datos.")
            return None
        

    def getPrecios(self, id_juego):
        if self.conexion and self.conexion.is_connected():
            cursor = self.conexion.cursor()
            consulta = "SELECT precio FROM datos_juego WHERE id_juego = %s"
            cursor.execute(consulta, (id_juego,))
            resultados = cursor.fetchall()
            if resultados:
                return [precio[0] for precio in resultados] 
            else:
                return None
        else:
            print("Error: No hay conexión a la base de datos.")
            return None


    def getOnlyName(self,ide):
        if self.conexion and self.conexion.is_connected():
            cursor = self.conexion.cursor()
            consulta = "SELECT nom_juego FROM Juegos WHERE id_juego = {}"
            cursor.execute(consulta,format(ide))
            resultado = cursor.fetchone() 
            if resultado:
                return resultado

    def getPreciosAndDates(self, id_juego):
            if self.conexion and self.conexion.is_connected():
                cursor = self.conexion.cursor()
                consulta = "SELECT precio,fecha FROM datos_juego WHERE id_juego = %s"
                cursor.execute(consulta, (id_juego,))
                resultados = cursor.fetchall()
                if resultados:
                    return [(precio, fecha) for precio, fecha in resultados]
                else:
                    return None
            else:
                print("Error: No hay conexión a la base de datos.")
                return None
