import mysql.connector 
from mysql.connector import Error
from datetime import datetime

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

    
    def obtener_lista_completa(self,id_servidor):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql ="""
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

    
    def obtener_lista_reciente(self,id_servidor):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()

                sql ="""
                SELECT j.nom_juego, dj.precio, dj.fecha 
                FROM lista_seguimiento ls
                JOIN Juegos j ON ls.id_juego = j.id_juego
                JOIN datos_juego dj ON j.id_juego = dj.id_juego
                WHERE dj.fecha = (SELECT MAX(dj2.fecha) FROM datos_juego dj2 WHERE dj2.id_juego = j.id_juego)
                AND ls.id_servidor = {} 
                ORDER BY j.nom_juego;
                """
                cursor.execute(sql.format(id_servidor))
                resultados = cursor.fetchall()
                return resultados
            
            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")


    def add_juego_lista(self, id_servidor, juego):
        if self.conexion.is_connected():
            try:
                cursor = self.conexion.cursor()
                cursor.execute("SELECT * FROM Juegos")
                resultados = cursor.fetchall()
                if resultados[1] in resultados:
                    add_datos = "INSERT INTO datos_juego (precio, fecha) VALUES ({}, {})"
                    cursor.execute(add_datos.format(juego[1],juego[2]))
                    add_segimineto = "INSERT INTO lista_seguimiento (id_servidor, id_juego) VALUES ({}, {})"
                    cursor.execute(add_segimineto.format(id_servidor, resultados[0]))
                else:
                    add_juego = "INSERT INTO Juegos (nom_juego) VALUES ([{}]);"
                    cursor.execute(add_juego.format(juego[0]))
                    select_id = "SELECT id_juego FROM Juegos WHERE nom_juego = {}"
                    cursor.execute(select_id.format(juego[0]))
                    id_juego = cursor.fetchall()
                    add_segimineto = "INSERT INTO lista_seguimiento (id_servidor, id_juego) VALUES ({}, {})"
                    cursor.execute(add_segimineto.format(id_servidor, id_juego[0]))
                    add_datos = "INSERT INTO datos_juego (precio, fecha) VALUES ({}, {})"
                    cursor.execute(add_datos.format(juego[1],juego[2]))

                                   

            


            except Error as ex:
                print(f"Error al intentar la conexión: {ex}")



    def cerrar_conexion(self):
        if self.conexion.is_connected():
            self.conexion.close()
            print("Conexión cerrada.")